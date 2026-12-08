import os
import json

import numpy as np

from typing import Literal
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field, field_validator

from analytics import (
    generate_dataset_profile,
    execute_analysis
)

from prompts import (
    QUERY_PLANNER_PROMPT,
    INSIGHTS_PROMPT,
    DATASET_REPORT_PROMPT
)


load_dotenv()


# =====================================================
# STRUCTURED QUERY PLAN
# =====================================================

class QueryPlan(BaseModel):

    supported: bool

    operation: Literal[
        "sum",
        "mean",
        "median",
        "count",
        "min",
        "max",
        "group_sum",
        "group_mean",
        "value_counts",
        "top_values",
        "missing_values",
        "correlation"
    ] | None = None

    column: str | None = None

    group_by: str | None = None

    limit: int = Field(
        default=10,
        ge=1,
        le=100
    )

    chart_type: Literal[
        "bar",
        "line",
        "pie",
        "table",
        "metric",
        "heatmap"
    ] = "table"

    explanation: str = "No explanation provided."

    @field_validator("limit", mode="before")
    @classmethod
    def validate_limit(cls, value):

        if value is None:
            return 10

        return value

    @field_validator("chart_type", mode="before")
    @classmethod
    def validate_chart_type(cls, value):

        if value is None:
            return "table"

        return value

    @field_validator("explanation", mode="before")
    @classmethod
    def validate_explanation(cls, value):

        if value is None:
            return "No explanation provided."

        return value

# =====================================================
# JSON SERIALIZATION
# =====================================================

def make_serializable(value):

    if isinstance(value, dict):

        return {
            str(key): make_serializable(item)
            for key, item in value.items()
        }

    if isinstance(value, (list, tuple)):

        return [
            make_serializable(item)
            for item in value
        ]

    if isinstance(value, np.generic):

        return make_serializable(value.item())

    if isinstance(value, float):

        if not np.isfinite(value):

            return None

    if value is None or isinstance(
        value, (str, int, float, bool)
    ):

        return value

    return str(value)


# =====================================================
# AZURE OPENAI CONNECTION
# =====================================================

def get_client():

    endpoint = os.getenv(
        "AZURE_OPENAI_ENDPOINT", ""
    ).rstrip("/")

    api_key = os.getenv(
        "AZURE_OPENAI_API_KEY"
    )

    deployment = os.getenv(
        "AZURE_OPENAI_DEPLOYMENT"
    )

    if not all([
        endpoint,
        api_key,
        deployment
    ]):

        raise ValueError(
            "Missing Azure OpenAI credentials in .env"
        )

    if not endpoint.endswith("/openai/v1"):

        endpoint += "/openai/v1"

    client = OpenAI(

        api_key=api_key,

        base_url=endpoint + "/",

        timeout=60.0

    )

    return client, deployment


# =====================================================
# COMMON LLM FUNCTION
# =====================================================

def generate_response(
    system_prompt,
    user_prompt,
    json_mode=False
):

    client, deployment = get_client()

    parameters = {

        "model": deployment,

        "messages": [

            {
                "role": "system",
                "content": system_prompt
            },

            {
                "role": "user",
                "content": user_prompt
            }

        ]

    }

    if json_mode:

        parameters["response_format"] = {

            "type": "json_object"

        }

    response = client.chat.completions.create(
        **parameters
    )

    content = response.choices[0].message.content

    if not content:

        raise ValueError(
            "Azure OpenAI returned an empty response."
        )

    return content


# =====================================================
# AGENT 1: DATA PROFILING AGENT
# =====================================================

def profiling_agent(df):

    if df.empty:

        raise ValueError(
            "The uploaded dataset is empty."
        )

    profile = generate_dataset_profile(df)

    return make_serializable(profile)


# =====================================================
# AGENT 2: QUERY PLANNING AGENT
# =====================================================

def query_planning_agent(question, profile):

    if not question.strip():

        raise ValueError(
            "Please enter a question."
        )

    user_prompt = json.dumps(

        {
            "question": question,
            "dataset_profile": profile
        },

        ensure_ascii=False,

        allow_nan=False

    )

    response = generate_response(

        QUERY_PLANNER_PROMPT,

        user_prompt,

        json_mode=True

    )

    plan = QueryPlan.model_validate_json(
        response
    )

    result = plan.model_dump()

    if result["supported"] and not result["operation"]:

        raise ValueError(
            "The AI did not select an analytical operation."
        )

    return result


# =====================================================
# AGENT 3: ANALYTICS EXECUTION AGENT
# =====================================================

def analytics_agent(df, plan):

    if not plan.get("supported"):

        raise ValueError(
            "This question is not supported by "
            "the current analytics engine."
        )

    limit = plan.get("limit") or 10

    result = execute_analysis(

        df=df,

        operation=plan["operation"],

        column=plan.get("column"),

        group_by=plan.get("group_by"),

        limit=limit

    )

    return make_serializable(result)


# =====================================================
# AGENT 4: BUSINESS INSIGHTS AGENT
# =====================================================

def insights_agent(
    question,
    profile,
    analysis_result
):

    user_prompt = json.dumps(

        make_serializable({

            "question": question,

            "dataset_profile": profile,

            "calculated_result": analysis_result

        }),

        ensure_ascii=False,

        allow_nan=False

    )

    return generate_response(

        INSIGHTS_PROMPT,

        user_prompt

    )


# =====================================================
# DATASET REPORT GENERATION
# =====================================================

def generate_dataset_report(df):

    profile = profiling_agent(df)

    user_prompt = json.dumps(

        profile,

        indent=4,

        ensure_ascii=False,

        allow_nan=False

    )

    return generate_response(

        DATASET_REPORT_PROMPT,

        user_prompt

    )


# =====================================================
# COMPLETE AI ANALYTICS FUNCTION
# =====================================================

def ask_data_question(df, question):

    profile = profiling_agent(df)

    plan = query_planning_agent(

        question,

        profile

    )

    if not plan["supported"]:

        return {

            "status": "Unsupported",

            "question": question,

            "message": plan["explanation"],

            "plan": plan

        }

    analysis_result = analytics_agent(

        df,

        plan

    )

    insights = insights_agent(

        question,

        profile,

        analysis_result

    )

    return {

        "status": "Completed",

        "question": question,

        "profile": profile,

        "plan": plan,

        "analysis": analysis_result,

        "insights": insights

    }


# =====================================================
# CONNECTION AND ANALYTICS TEST
# =====================================================

if __name__ == "__main__":

    import pandas as pd

    print("\nDataPilot AI - Connection Test\n")

    response = generate_response(

        "You are a helpful AI assistant.",

        "Reply only with: DataPilot AI Connected Successfully!"

    )

    print(response)

    df = pd.DataFrame({

        "Product": [
            "Laptop",
            "Phone",
            "Tablet",
            "Laptop",
            "Phone"
        ],

        "Region": [
            "Hyderabad",
            "Bengaluru",
            "Chennai",
            "Hyderabad",
            "Bengaluru"
        ],

        "Revenue": [
            50000,
            25000,
            15000,
            60000,
            30000
        ]

    })

    question = (
        "Which product generates the highest total revenue?"
    )

    print("\nTesting AI Analytics Agents\n")

    result = ask_data_question(
        df,
        question
    )

    print(

        json.dumps(

            result,

            indent=4,

            ensure_ascii=False

        )

    )

    if result["status"] == "Completed":

        print(
            "\nDataPilot AI Analytics Agents Working!"
        )