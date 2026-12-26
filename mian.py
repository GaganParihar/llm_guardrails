import re
from pydantic import BaseModel, ValidationError

# INPUT VALIDATION - LENGTH CHECK
def check_input(message):
    if len(message) > 1000:
        return False
    return True

# PII PROTECTION/MASKING
def mask_pii(message):
    message = re.sub(
        r'[\w.-]+@[\w.-]+\.\w+',
        '[EMAIL]',
        message
    )
    message = re.sub(
        r'\b\d{10}\b',
        '[PHONE]',
        message
    )
    return message


# OUTPUT VALIDATION AND RESPONSE CHECKING
class AIResponse(BaseModel):
    answer: str
    safe: bool

def validate_output(output):
    try:
        result = AIResponse(**output)
        return result
    except ValidationError:
        return None

# APPLICATION

user_input = input("Ask something: ")
if not check_input(user_input):
    print("Input rejected!")
else:
    safe_input = mask_pii(user_input)
    print("\nProcessed input:", safe_input)

    # Simulated AI response
    ai_output = {
        "answer": "This is a sample response.",
        "safe": True
    }

    result = validate_output(ai_output)
    if result:
        print("\nValidated response:")
        print(result.answer)
    else:
        print("Invalid AI response!")
