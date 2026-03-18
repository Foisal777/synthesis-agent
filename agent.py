import requests
import time

# Agent 1 - Planner
def planner_agent(task):
    print(f"\n🤖 Planner Agent: Task পেয়েছি - '{task}'")
    steps = [
        f"Step 1: '{task}' সম্পর্কে তথ্য সংগ্রহ করো",
        f"Step 2: তথ্য বিশ্লেষণ করো",
        f"Step 3: সমাধান তৈরি করো"
    ]
    print("📋 Plan তৈরি হলো:")
    for step in steps:
        print(f"   {step}")
    return steps

# Agent 2 - Executor
def executor_agent(steps):
    print(f"\n⚙️ Executor Agent: Plan execute করছি...")
    results = []
    for step in steps:
        time.sleep(1)
        result = f"✅ Complete: {step}"
        print(f"   {result}")
        results.append(result)
    return results

# Agent 3 - Reporter
def reporter_agent(results):
    print(f"\n📊 Reporter Agent: Final report তৈরি করছি...")
    print("\n===== FINAL REPORT =====")
    for r in results:
        print(r)
    print("========================")
    print("✨ সব agents মিলে কাজ সম্পন্ন করেছে!")

# Main - সব agent একসাথে কাজ করবে
if __name__ == "__main__":
    print("🚀 Multi-Agent System শুরু হচ্ছে...")
    task = input("কী কাজ করতে চাও? : ")
    
    # Agent chain
    plan = planner_agent(task)
    results = executor_agent(plan)
    reporter_agent(results)
