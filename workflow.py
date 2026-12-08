import json

import pandas as pd

from typing import TypedDict
from langgraph.graph import StateGraph, START, END

from agents import (
    profiling_agent,
    query_planning_agent,
    analytics_agent,
    insights_agent
)


# =====================================================
# SHARED ANALYTICS STATE
# =====================================================

class AnalyticsState(TypedDict, total=False):

    dataframe: pd.DataFrame

    question: str

    profile: dict

    plan: dict

    analysis: dict

    insights: str

    status: str

    message: str

    error: str


# =====================================================
# NODE 1: DATA PROFILING AGENT
# =====================================================

def profiling_node(state: AnalyticsState):

    print("\n[1/4] Data Profiling Agent Running...")

    profile = profiling_agent(
        state["dataframe"]
    )

    return {

        "profile": profile,

        "status": "Dataset profiling completed"

    }


# =====================================================
# NODE 2: QUERY PLANNING AGENT
# =====================================================

def planning_node(state: AnalyticsState):

    print("\n[2/4] Query Planning Agent Running...")

    plan = query_planning_agent(

        question=state["question"],

        profile=state["profile"]

    )

    return {

        "plan": plan,

        "status": "Query planning completed"

    }


# =====================================================
# CONDITIONAL ROUTING
# =====================================================

def route_query(state: AnalyticsState):

    plan = state.get("plan", {})

    if plan.get("supported", False):

        print("Routing: Supported analytical operation")

        return "execute"

    print("Routing: Unsupported analytical operation")

    return "unsupported"


# =====================================================
# NODE 3: ANALYTICS EXECUTION AGENT
# =====================================================

def analytics_node(state: AnalyticsState):

    print("\n[3/4] Analytics Execution Agent Running...")

    result = analytics_agent(

        df=state["dataframe"],

        plan=state["plan"]

    )

    return {

        "analysis": result,

        "status": "Analytics execution completed"

    }


# =====================================================
# NODE 4: BUSINESS INSIGHTS AGENT
# =====================================================

def insights_node(state: AnalyticsState):

    print("\n[4/4] Business Insights Agent Running...")

    insights = insights_agent(

        question=state["question"],

        profile=state["profile"],

        analysis_result=state["analysis"]

    )

    return {

        "insights": insights,

        "status": "Completed"

    }


# =====================================================
# UNSUPPORTED QUERY HANDLER
# =====================================================

def unsupported_node(state: AnalyticsState):

    return {

        "status": "Unsupported",

        "message": state.get(
            "plan", {}
        ).get(
            "explanation",
            "This analytical operation is not supported."
        )

    }


# =====================================================
# BUILD LANGGRAPH WORKFLOW
# =====================================================

def build_workflow():

    graph = StateGraph(AnalyticsState)

    graph.add_node(

        "profiler",

        profiling_node

    )

    graph.add_node(

        "planner",

        planning_node

    )

    graph.add_node(

        "analytics",

        analytics_node

    )

    graph.add_node(

        "insights",

        insights_node

    )

    graph.add_node(

        "unsupported",

        unsupported_node

    )

    # Workflow entry point

    graph.add_edge(

        START,

        "profiler"

    )

    graph.add_edge(

        "profiler",

        "planner"

    )

    # Conditional routing

    graph.add_conditional_edges(

        "planner",

        route_query,

        {

            "execute": "analytics",

            "unsupported": "unsupported"

        }

    )

    graph.add_edge(

        "analytics",

        "insights"

    )

    graph.add_edge(

        "insights",

        END

    )

    graph.add_edge(

        "unsupported",

        END

    )

    return graph.compile()


analytics_workflow = build_workflow()


# =====================================================
# EXECUTE ANALYTICS WORKFLOW
# =====================================================

def run_analytics(df, question):

    if df.empty:

        return {

            "status": "Failed",

            "error": "The dataset is empty."

        }

    if not question.strip():

        return {

            "status": "Failed",

            "error": "Please enter a question."

        }

    try:

        initial_state = {

            "dataframe": df,

            "question": question,

            "status": "Running"

        }

        result = analytics_workflow.invoke(
            initial_state
        )

        # Remove raw dataset from exported results

        result.pop("dataframe", None)

        return result

    except Exception as error:

        return {

            "status": "Failed",

            "question": question,

            "error": str(error)

        }


# =====================================================
# WORKFLOW TEST
# =====================================================

if __name__ == "__main__":

    print("\n" + "=" * 65)

    print("DataPilot AI - Agentic Analytics Workflow")

    print("=" * 65)

    df = pd.DataFrame({

        "Product": [

            "Laptop",

            "Phone",

            "Tablet",

            "Laptop",

            "Phone"

        ],

        "Revenue": [

            50000,

            25000,

            15000,

            60000,

            30000

        ],

        "Region": [

            "Hyderabad",

            "Bengaluru",

            "Chennai",

            "Hyderabad",

            "Bengaluru"

        ]

    })

    question = (
        "Which product generates the highest total revenue?"
    )

    result = run_analytics(

        df,

        question

    )

    if result["status"] == "Completed":

        print("\nANALYTICS WORKFLOW COMPLETED")

        print("\nQuestion:")

        print(result["question"])

        print("\nAI Query Plan:")

        print(

            json.dumps(

                result["plan"],

                indent=4

            )

        )

        print("\nCalculated Results:")

        print(

            json.dumps(

                result["analysis"],

                indent=4

            )

        )

        print("\nBusiness Insights:")

        print(result["insights"])

        print("\nDataPilot AI Workflow Working Successfully!")

    elif result["status"] == "Unsupported":

        print("\nUnsupported Question")

        print(result["message"])

    else:

        print("\nWorkflow Failed")

        print(

            result.get(

                "error",

                "Unknown error"

            )

        )