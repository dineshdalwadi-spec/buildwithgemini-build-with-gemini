import os
import vertexai

PROJECT_ID = os.environ.get("GOOGLE_CLOUD_PROJECT", "qwiklabs-gcp-04-57decb8a8d96")
LOCATION = os.environ.get("GOOGLE_CLOUD_LOCATION", "us-east1")

print(f"Initializing vertexai with project={PROJECT_ID}, location={LOCATION}")
client = vertexai.Client(project=PROJECT_ID, location=LOCATION)

print("Creating memory bank instance...")
memory_bank = client.agent_engines.create()

resource_name = memory_bank.api_resource.name
memory_bank_id = resource_name.split("/")[-1]

print("MEMORY_BANK_ID:", memory_bank_id)
print("resource name :", resource_name)
