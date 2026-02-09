from langgraph.graph import StateGraph, END
from graph.state import ImageGraphState
from graph.node_constants import REFINE_PROMPT, GENERATE_IMAGES
from graph.nodes.prompt_fix import refine_prompt
from graph.nodes.image_gen import generate_images

workflow = StateGraph(ImageGraphState)

# Nodes
workflow.add_node(REFINE_PROMPT, refine_prompt)
workflow.add_node(GENERATE_IMAGES, generate_images)

# Edges
workflow.set_entry_point(REFINE_PROMPT)
workflow.add_edge(REFINE_PROMPT, GENERATE_IMAGES)
workflow.add_edge(GENERATE_IMAGES, END)

app = workflow.compile()
