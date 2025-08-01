import gradio as gr

def scrape_facebook(url):
    return f"Scrape realizado exitosamente para: {url}"

iface = gr.Interface(fn=scrape_facebook, inputs="text", outputs="text")
app = gr.mount_gradio_app(app=None, blocks=iface, path="/")