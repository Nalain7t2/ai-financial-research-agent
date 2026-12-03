from agent_app.services import run_financial_research_agent

print("Testing Financial Agent directly...\n")

query = "Nvidia ke 2 shares khareedne ke liye kitne PKR chahiye honge? Aur Nvidia ki taaza market news kya hai?"

result = run_financial_research_agent(query)

print("\n" + "=" * 50)
print("FINAL REPORT:")
print(result.get("final_report"))
print("=" * 50)