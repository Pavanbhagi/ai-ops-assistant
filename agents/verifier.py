def verifier_agent(data):
    if not data:
        return {"status": "failed", "reason": "No data"}

    return {
        "status": "verified",
        "result": data
    }
