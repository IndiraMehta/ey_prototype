class QAAgent:
    def assess(self, validation):
        explanation = []

        if validation["name_score"] < 70:
            explanation.append("Name mismatch with NPI registry")
        if validation["address_score"] < 70:
            explanation.append("Address mismatch across sources")

        score = validation["overall_score"]

        priority = "LOW"
        if score < 50:
            priority = "HIGH"
        elif score < 75:
            priority = "MEDIUM"

        return {
            "confidence": score,
            "priority": priority,
            "explanation": "; ".join(explanation)
        }
