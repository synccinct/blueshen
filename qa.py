import json

def quality_gate(ai_payload):
    """
    Evaluates the AI's analysis. If it lacks required fields or confidence, 
    it rejects it (simulating a loop back to the agent).
    """
    required_keys = ["eliminate", "reduce", "raise_factors", "create", "confidence_score"]
    
    # 1. Check for structural integrity
    for key in required_keys:
        if key not in ai_payload:
            return False, f"Missing key: {key}"
            
    # 2. Check for AI confidence
    if ai_payload["confidence_score"] < 0.85:
        return False, f"Confidence too low: {ai_payload['confidence_score']}"
        
    return True, "Approved"

def simulate_webhook_receiver():
    """Simulates receiving the analyzed, generic data from the AI via n8n."""
    print("[*] Waiting for AI Agent analysis from n8n...")
    
    # Mock agnostic data representing what the AI should output
    ai_analyzed_data = {
        "eliminate": ["Expensive_Legacy_Feature", "Redundant_Middleman"],
        "reduce": {"Over_Served_Feature": 0.5, "Complex_Onboarding": 0.2},
        "raise_factors": {"Core_Value_Prop": 1.5},
        "create": {"New_Adjacent_Value": 9, "Untapped_Emotional_Appeal": 8},
        "confidence_score": 0.92,
        "six_paths_insight": "Path 1 indicates a high crossover with adjacent industries, suggesting we can capture non-customers by simplifying the core offering."
    }
    
    approved = False
    attempts = 0
    
    # Quality Gate Loop
    while not approved and attempts < 3:
        attempts += 1
        print(f"[*] Quality Gate Check (Attempt {attempts})...")
        approved, msg = quality_gate(ai_analyzed_data)
        
        if not approved:
            print(f"    [!] Rejected: {msg}. Looping back to AI Agent...")
            ai_analyzed_data["confidence_score"] += 0.1 # Mock fix
        else:
            print(f"    [+] Approved! Passing data to Strategy Engine.")
            
    return ai_analyzed_data

if __name__ == "__main__":
    # approved_data = simulate_webhook_receiver()
    pass