# recommender.py
from langgraph.graph import StateGraph, END
from typing import TypedDict, List
from models import ASINRecommendation, FinalProduct
from scraper import search_amazon
from utils import query_type, recommendation_gen, formater_output


class RecommenderState(TypedDict):
    user_query: str
    products: list
    relevant: bool
    recommendation: List[ASINRecommendation]
    response: List[FinalProduct]


def classify(state: RecommenderState) -> RecommenderState:
    relevant = query_type(state["user_query"])
    return {**state, "relevant": relevant}


def scrape(state: RecommenderState) -> RecommenderState:
    products = search_amazon(state["user_query"])
    return {**state, "products": products}


def recommend(state: RecommenderState) -> RecommenderState:
    # This node will now only be called if products exist
    recommendations = recommendation_gen(state["user_query"], state["products"])
    return {**state, "recommendation": recommendations}


def format(state: RecommenderState) -> RecommenderState:
    final = formater_output(state["recommendation"], state["products"])
    return {**state, "response": final}


# This router now checks BOTH relevance and if products were found
def route_after_classify(state: RecommenderState) -> str:
    return "scrape" if state["relevant"] else END

def route_after_scrape(state: RecommenderState) -> str:
    # If the products list is NOT empty, proceed. Otherwise, end.
    return "recommend" if state["products"] else END


def build_graph():
    graph = StateGraph(RecommenderState)
    graph.add_node("classify", classify)
    graph.add_node("scrape", scrape)
    graph.add_node("recommend", recommend)
    graph.add_node("format_output", format)
    
    graph.set_entry_point("classify")
    graph.add_conditional_edges("classify", route_after_classify,{"scrape":"scrape",END:END})
    graph.add_conditional_edges("scrape", route_after_scrape,{"recommend":"recommend",END:END})
    graph.add_edge("recommend", "format_output")
    graph.add_edge("format_output", END)

    return graph.compile()

app=build_graph()
from IPython.display import Image

Image(app.get_graph().draw_mermaid_png())

with open("graph.png", "wb") as f:
    f.write(app.get_graph().draw_mermaid_png())