import os
import logging
import vertexai
from dotenv import load_dotenv
from vertexai import agent_engines
from dotenv import set_key

logging.getLogger("google_adk").setLevel(logging.CRITICAL)
logging.getLogger("asyncio").setLevel(logging.CRITICAL)

load_dotenv()

PROJECT_ID = os.getenv("PROJECT_ID")
LOCATION = os.getenv("LOCATION")
BUCKET_NAME = os.getenv("BUCKET_NAME")
SERVICE_ACCOUNT = "teradata-agent-runner@nithin-usbaws-aiml-solns-demos.iam.gserviceaccount.com"

vertexai.init(
    project=PROJECT_ID,
    location=LOCATION,
    staging_bucket=BUCKET_NAME,
)

if __name__ == "__main__":
    remote_app = agent_engines.create(
        display_name="teradata-data-agent",
        description="A Teradata assistant agent with MCP",
        resource_limits={"cpu": "2", "memory": "4Gi"}, 
        min_instances=1,
        max_instances=1,
        agent_engine=agent_engines.ModuleAgent(
            module_name="dataagent.agent",
            agent_name="agent_app",
            register_operations={
                "": [
                    "get_session",
                    "list_sessions",
                    "create_session",
                    "delete_session",
                ],
                "async": [
                    "async_get_session",
                    "async_list_sessions",
                    "async_create_session",
                    "async_delete_session",
                ],
                "stream": ["stream_query", "streaming_agent_run_with_events"],
                "async_stream": ["async_stream_query"],
            },
        ),
        requirements=[
            "google-adk",
            "google-cloud-aiplatform[agent_engines,adk]",
            "google-auth",
            "pydantic",
            "python-dotenv",
            "httpx",
            "cloudpickle",
            "absl-py",
            "pandas",
            "matplotlib"
        ],
        extra_packages=[
            "dataagent/__init__.py",
            "dataagent/agent.py",
            "dataagent/.env",
            "dataagent/db_schema.json",
            "dataagent/sql_examples.json",
            "dataagent/prompts.py",
            "dataagent/business_intelligence.py"
        ],
        env_vars={
            "PROJECT_ID": PROJECT_ID,
            "LOCATION": LOCATION,
            "MCP_SERVER_URL": os.getenv("MCP_SERVER_URL"),
            "GOOGLE_MODEL_PRO": os.getenv("GOOGLE_MODEL_PRO", "gemini-2.5-pro"),
            "GOOGLE_MODEL_FLASH": os.getenv("GOOGLE_MODEL_FLASH", "gemini-2.5-flash"),
        },
        service_account=SERVICE_ACCOUNT,
    )