import json

class BlueOceanStrategy:
    def __init__(self, baseline_curve):
        self.baseline = baseline_curve
        self.new_curve = baseline_curve.copy()

    def apply_ai_insights(self, ai_data):
        """Applies the approved AI data to the mathematical vector transformation."""
        print("\n=== Applying Four Actions ===")
        
        # 1. Eliminate
        for factor in ai_data.get("eliminate", []):
            if factor in self.new_curve:
                del self.new_curve[factor]
                print(f"[-] Eliminated: {factor}")

        # 2. Reduce
        for factor, scale in ai_data.get("reduce", {}).items():
            if factor in self.new_curve:
                self.new_curve[factor] *= scale
                print(f"[v] Reduced: {factor} by {scale}")

        # 3. Raise
        for factor, scale in ai_data.get("raise_factors", {}).items():
            if factor in self.new_curve:
                self.new_curve[factor] *= scale
                print(f"[^] Raised: {factor} by {scale}")

        # 4. Create
        for factor, val in ai_data.get("create", {}).items():
            self.new_curve[factor] = val
            print(f"[+] Created: {factor} at {val}")

    def export_strategy(self, ai_data, output_path):
        """Compiles the final generic JSON output."""
        final_output = {
            "strategy_status": "Completed",
            "red_ocean_baseline": self.baseline,
            "blue_ocean_curve": self.new_curve,
            "strategic_narrative": ai_data.get("six_paths_insight", "No narrative provided.")
        }
        
        with open(output_path, 'w') as f:
            json.dump(final_output, f, indent=4)
        print(f"\n[+] Final Strategy JSON written to: {output_path}")


if __name__ == "__main__":
    # Example Agnostic Baseline representing standard industry factors
    red_ocean = {
        "Expensive_Legacy_Feature": 9, 
        "Redundant_Middleman": 8, 
        "Over_Served_Feature": 7, 
        "Complex_Onboarding": 6, 
        "Core_Value_Prop": 4
    }
    
    # In full production, this mock data is replaced by the return from quality_gate_sim.py
    mock_approved_ai_data = {
        "eliminate": ["Expensive_Legacy_Feature", "Redundant_Middleman"],
        "reduce": {"Over_Served_Feature": 0.5, "Complex_Onboarding": 0.2},
        "raise_factors": {"Core_Value_Prop": 2.0},
        "create": {"New_Adjacent_Value": 9, "Untapped_Emotional_Appeal": 8},
        "six_paths_insight": "Path 1 indicates high crossover with adjacent industries."
    }

    engine = BlueOceanStrategy(red_ocean)
    engine.apply_ai_insights(mock_approved_ai_data)
    engine.export_strategy(mock_approved_ai_data, 'final_strategy_output.json')