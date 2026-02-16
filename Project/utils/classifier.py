def classify_document(text):
    text = text.lower()

    if any(word in text for word in ["salary", "employee", "recruitment", "hr"]):
        return "HR"

    elif any(word in text for word in ["invoice", "tax", "payment", "budget"]):
        return "Finance"

    elif any(word in text for word in ["process", "workflow", "operations", "logistics"]):
        return "Operations"

    elif any(word in text for word in ["contract", "law", "agreement", "legal"]):
        return "Legal"

    else:
        return "Unknown"
