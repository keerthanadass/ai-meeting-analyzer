from openai import OpenAI

print("🔥 Starting program...")

# ✅ NVIDIA NIM endpoint
client = OpenAI(
    api_key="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",
    base_url="https://integrate.api.nvidia.com/v1"
)

print("✅ Client initialized")

# STEP 1: Read file
with open("meeting.txt", "r") as f:
    text = f.read()

print("✅ File loaded")

# STEP 2: Split
chunks = text.split("\n")
print("✅ Text split")

# STEP 3: Retrieval
query = "decisions tasks viewpoints"

def score(chunk, query):
    return sum(word.lower() in chunk.lower() for word in query.split())

ranked = sorted(chunks, key=lambda x: score(x, query), reverse=True)
context = "\n".join([c for c in ranked if c.strip()][:5])

print("✅ Context ready")

# STEP 4: Prompt
prompt = f"""
Extract:
1. Decisions
2. Tasks (with person)
3. Viewpoints

Transcript:
{context}
"""

print("🚀 Sending request to NVIDIA NIM...")

# STEP 5: API call
response = client.chat.completions.create(
    model="meta/llama3-70b-instruct",  # 🔥 NVIDIA model
    messages=[{"role": "user", "content": prompt}],
    temperature=0.3
)

print("✅ Response received!")

# STEP 6: Output
print("\n🤖 AI Analysis:\n")
print(response.choices[0].message.content)