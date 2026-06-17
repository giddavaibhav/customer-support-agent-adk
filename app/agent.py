import google.generativeai as genai

# Configure Gemini API Key
genai.configure(api_key="YOUR_API_KEY")
model = genai.GenerativeModel("gemini-2.5-flash")

shipping_faq = {
    "shipping rates": "Standard Shipping: $5.99, Express Shipping: $12.99, Free shipping above $50.",
    "tracking": "Track your order using the tracking page on our website.",
    "delivery": "Standard delivery takes 3-5 business days. Express delivery takes 1-2 business days.",
    "returns": "Free returns within 30 days of delivery.",
    "lost package": "Contact customer support with your order number."
}

def classify_query(query):
    keywords = [
        "shipping", "tracking", "delivery",
        "return", "refund", "package", "order"
    ]

    for word in keywords:
        if word in query.lower():
            return "shipping"

    return "unrelated"


def answer_shipping(query):
    prompt = f"""
    You are a customer support assistant.

    FAQ:
    {shipping_faq}

    Customer Question:
    {query}
    """

    response = model.generate_content(prompt)
    return response.text


def main():
    print("Customer Support Agent")
    print("Type 'exit' to quit\n")

    while True:
        query = input("You: ")

        if query.lower() == "exit":
            break

        category = classify_query(query)

        if category == "shipping":
            print("\nAgent:", answer_shipping(query))
        else:
            print(
                "\nAgent: Sorry, I only answer shipping-related questions."
            )

        print()


if __name__ == "__main__":
    main()