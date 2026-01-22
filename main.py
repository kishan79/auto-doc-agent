import os
import time
from dotenv import load_dotenv
from relevanceai import RelevanceAI
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

load_dotenv()

# Initialize Relevance AI
client = RelevanceAI(
    api_key=os.getenv("RELEVANCE_API_KEY"),
    region=os.getenv("RELEVANCE_REGION"), 
    project=os.getenv("RELEVANCE_PROJECT_ID")
)

TRIGGER_TAG = "# @doc-me"

class CodeWatcherHandler(FileSystemEventHandler):
    def on_modified(self, event):
        if event.is_directory or not event.src_path.endswith(".py"):
            return

        with open(event.src_path, "r") as f:
            content = f.read()

        if TRIGGER_TAG in content:
            print(f"✨ Trigger detected in {event.src_path}. Processing...")
            
            try:
                # Trigger the Relevance AI Tool
                # Use the Tool ID from your dashboard
                tool_id = os.getenv("RELEVANCE_TOOL_ID")
                my_tool = client.tools.retrieve_tool(tool_id)
                response = my_tool.trigger(
                    params={"code_snippet": content}
                )
                out = response.output
                if isinstance(out, str) and out.strip():
                    improved_code = out
                elif isinstance(out, dict):
                    for key in ("value", "result", "answer", "code", "documented_code", "output"):
                        v = out.get(key)
                        if isinstance(v, str) and v.strip():
                            improved_code = v
                            break
                    else:
                        improved_code = next((v for v in out.values() if isinstance(v, str) and v.strip()), None)
                    if improved_code is None:
                        print("❌ Error: Tool returned empty output. In Relevance AI, set the tool's output mapping "
                              "so the documented code is exposed (e.g. {{llm.answer}} or the last step's result).")
                        return
                else:
                    print("❌ Error: Unexpected tool output type:", type(out))
                    return

                # Clean up the trigger tag and update the file
                final_code = improved_code.replace(TRIGGER_TAG, "# ✅ AI Documented")
                
                with open(event.src_path, "w") as f:
                    f.write(final_code)
                
                print(f"🚀 Success! {event.src_path} has been refactored.")
            except Exception as e:
                print(f"❌ Error: {e}")

if __name__ == "__main__":
    path = "./src"
    if not os.path.exists(path):
        os.makedirs(path)

    event_handler = CodeWatcherHandler()
    observer = Observer()
    observer.schedule(event_handler, path, recursive=False)
    
    print(f"👀 Watching {path} for '{TRIGGER_TAG}' triggers...")
    observer.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()