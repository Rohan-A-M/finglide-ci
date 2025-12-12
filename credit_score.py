def process_score(score):
    if score < 0 or score > 850:
        return "Invalid"
    elif score >= 700:
        return "Approved"
    else:
        return "Rejected"

if __name__ == "__main__":
    print("FinGlide Credit Score Processing...")
