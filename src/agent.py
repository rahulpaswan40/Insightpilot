from typing import TypedDict, Any
import pandas as pd

from langgraph.graph import StateGraph, END
from src.analysis import calculate_kpis


class AgentState(TypedDict):
    question: str
    data: Any
    result: Any
    response: str
    error: str


def understand_question(state: AgentState):
    """Understand the user's question and prepare it for analysis."""
    question = state["question"].lower().strip()

    if not question:
        return {
            "error": "Please enter a question.",
            "result": None
        }

    return {"error": "", "result": None}


def run_analysis(state: AgentState):
    """Run the appropriate analysis based on the question."""
    if state.get("error"):
        return state

    df = state["data"]
    question = state["question"].lower()

    if not isinstance(df, pd.DataFrame) or df.empty:
        return {
            "error": "No valid dataset found. Please upload a CSV file.",
            "result": None
        }

    try:
        # Calculate the main KPIs
        kpis = calculate_kpis(df)

        # Revenue, profit and order-related questions
        if any(word in question for word in [
            "revenue", "sales", "profit", "order",
            "kpi", "performance", "overview", "total"
        ]):
            result = kpis.copy()

        else:
            result = kpis.copy()

        # Regional analysis
        if "region" in question:
            if "region" not in df.columns:
                raise ValueError("The dataset does not contain a region column.")

            regional = (
                df.groupby("region")
                .agg(
                    revenue=("sales", "sum"),
                    profit=("profit", "sum")
                )
                .reset_index()
                .sort_values("revenue", ascending=False)
            )

            result["regional_analysis"] = regional.to_dict(
                orient="records"
            )

        # Product analysis
        if any(word in question for word in [
            "product", "products", "top product", "best selling"
        ]):
            if "product_name" not in df.columns:
                raise ValueError(
                    "The dataset does not contain a product_name column."
                )

            products = (
                df.groupby("product_name")
                .agg(
                    revenue=("sales", "sum"),
                    profit=("profit", "sum")
                )
                .reset_index()
                .sort_values("revenue", ascending=False)
                .head(10)
            )

            result["top_products"] = products.to_dict(
                orient="records"
            )

        return {
            "result": result,
            "error": ""
        }

    except Exception as exc:
        return {
            "result": None,
            "error": str(exc)
        }


def generate_response(state: AgentState):
    """Generate a readable business response."""
    if state.get("error"):
        return {"response": f"Analysis error: {state['error']}"}

    result = state.get("result")

    if not result:
        return {"response": "No analysis results were generated."}

    revenue = result.get("total_revenue", 0)
    profit = result.get("total_profit", 0)
    orders = result.get("total_orders", 0)
    margin = result.get("profit_margin", 0)

    lines = [
        "Sales Analysis Results",
        "",
        f"Total Revenue: {revenue:,.2f}",
        f"Total Profit: {profit:,.2f}",
        f"Total Orders: {orders:,}",
        f"Profit Margin: {margin:.2f}%",
    ]

    regional = result.get("regional_analysis")

    if regional:
        lines.extend(["", "Regional Performance:"])

        for item in regional:
            lines.append(
                f"- {item['region']}: "
                f"Revenue {item['revenue']:,.2f}, "
                f"Profit {item['profit']:,.2f}"
            )

    products = result.get("top_products")

    if products:
        lines.extend(["", "Top 10 Products by Revenue:"])

        for index, item in enumerate(products, start=1):
            lines.append(
                f"{index}. {item['product_name']}: "
                f"Revenue {item['revenue']:,.2f}, "
                f"Profit {item['profit']:,.2f}"
            )

    return {"response": "\n".join(lines)}


def build_agent():
    """Build and compile the LangGraph workflow."""
    workflow = StateGraph(AgentState)

    workflow.add_node("understand", understand_question)
    workflow.add_node("analyze", run_analysis)
    workflow.add_node("respond", generate_response)

    workflow.set_entry_point("understand")

    workflow.add_edge("understand", "analyze")
    workflow.add_edge("analyze", "respond")
    workflow.add_edge("respond", END)

    return workflow.compile()


agent = build_agent()


def ask_agent(question: str, df: pd.DataFrame):
    """Ask a question about the uploaded dataset."""
    result = agent.invoke({
        "question": question,
        "data": df,
        "result": None,
        "response": "",
        "error": ""
    })

    return result["response"]