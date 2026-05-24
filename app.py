import chainlit as cl
from connectToMemory import buildChain

@cl.on_chat_start
async def start():
    await cl.Message(
        content="**Medical Chatbot Ready!**\nAsk me anything based on the medical documents."
    ).send()

    cl.user_session.set("chain", buildChain())

@cl.on_message
async def main(message: cl.Message):
    chain = cl.user_session.get("chain")

    async with cl.Step(name="Searching documents....."):
        response = await cl.make_async(chain.invoke)({"query": message.content})

    answer = response["result"]
    sources = response["source_documents"]

    source_text = "\n\n**Sources:**\n"
    for i, doc in enumerate(sources):
        source = doc.metadata.get("source", "unknown")
        snippet = doc.page_content[:150].replace("\n", " ")
        source_text += f"\n**[{i+1}]** `{source}`\n> {snippet}...\n"

    await cl.Message(content=answer + source_text).send()