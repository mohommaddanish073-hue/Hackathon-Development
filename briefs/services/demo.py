"""Demo mode: the section 9 sample and its fixed analysis."""
import re

from briefs.schemas import AnalysisReply

DEMO_SAMPLE = (
    "I want a modern e-commerce website for my clothing business, with user login, "
    "product pages and online payment. My budget is Rs 30,000."
)


class DemoScopeError(Exception):
    """Raised when demo mode gets text other than the sample."""

    def __init__(self):
        super().__init__("demo_scope")
        self.user_message = (
            "Live analysis is not set up. Demo mode only analyses the example request. "
            "Add a GEMINI_API_KEY to analyse your own text."
        )
        self.code = "demo_scope"


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", (text or "").strip()).lower()


def is_sample(text: str) -> bool:
    return normalize_text(text) == normalize_text(DEMO_SAMPLE)


def demo_reply() -> AnalysisReply:
    return AnalysisReply.model_validate(
        {
            "project_title": "Clothing Store Website",
            "project_type": "Website",
            "overview": (
                "An e-commerce website for a clothing business with user login, "
                "product pages and online payment."
            ),
            "points": [
                {
                    "category": "E-commerce website",
                    "value": "E-commerce website",
                    "status": "confirmed",
                    "source_quote": "e-commerce website",
                    "reason": "The client said they want an e-commerce website for a clothing business.",
                    "priority": 1,
                },
                {
                    "category": "User login",
                    "value": "User login",
                    "status": "confirmed",
                    "source_quote": "user login",
                    "reason": "The client listed user login as a feature.",
                    "priority": 3,
                },
                {
                    "category": "Product pages",
                    "value": "Product pages",
                    "status": "confirmed",
                    "source_quote": "product pages",
                    "reason": "The client listed product pages as a feature.",
                    "priority": 3,
                },
                {
                    "category": "Online payment",
                    "value": "Online payment",
                    "status": "confirmed",
                    "source_quote": "online payment",
                    "reason": "The client listed online payment as a feature.",
                    "priority": 3,
                },
                {
                    "category": "Budget",
                    "value": "Rs 30,000",
                    "status": "confirmed",
                    "source_quote": "Rs 30,000",
                    "reason": "The client stated a budget of Rs 30,000.",
                    "priority": 2,
                },
                {
                    "category": "Visual style",
                    "value": "modern",
                    "status": "unclear",
                    "source_quote": "modern",
                    "reason": "Modern can mean different styles, so the client needs to choose one.",
                    "question": "Which style feels closest to what you want?",
                    "priority": 6,
                    "choices": [
                        {
                            "label": "Clean and minimal",
                            "description": "Open space, simple type and few decorations.",
                            "effect": "Less custom design work and a calm look.",
                        },
                        {
                            "label": "Bold and colourful",
                            "description": "Strong colours and large pictures.",
                            "effect": "Needs more design rounds to get the colours right.",
                        },
                        {
                            "label": "Elegant and premium",
                            "description": "Soft colours, fine lines and careful spacing.",
                            "effect": "Needs more time on images and typography.",
                        },
                    ],
                },
                {
                    "category": "Deadline",
                    "value": None,
                    "status": "missing",
                    "source_quote": None,
                    "reason": "A deadline decides the schedule and the scope.",
                    "question": "By what date do you need it live?",
                    "priority": 2,
                    "choices": [
                        {
                            "label": "As soon as possible",
                            "description": "The client wants it at the earliest date.",
                            "effect": "A short schedule may change the scope or add rush work.",
                        },
                        {
                            "label": "Within one month",
                            "description": "A date about four weeks from now.",
                            "effect": "A normal schedule with regular updates.",
                        },
                        {
                            "label": "On a fixed date",
                            "description": "The client has an exact date in mind.",
                            "effect": "We plan the work backwards from that date.",
                        },
                    ],
                },
                {
                    "category": "Number of products",
                    "value": None,
                    "status": "missing",
                    "source_quote": None,
                    "reason": "The number of products changes how the catalogue is built.",
                    "question": "About how many products will you sell?",
                    "priority": 3,
                    "choices": [
                        {
                            "label": "Up to 20 products",
                            "description": "A small catalogue.",
                            "effect": "Products can be added by hand.",
                        },
                        {
                            "label": "20 to 100 products",
                            "description": "A medium catalogue.",
                            "effect": "A simple bulk import saves time.",
                        },
                        {
                            "label": "More than 100 products",
                            "description": "A large catalogue.",
                            "effect": "We need filters, search and a planned import.",
                        },
                    ],
                },
                {
                    "category": "Content owner",
                    "value": None,
                    "status": "missing",
                    "source_quote": None,
                    "reason": "Someone must give the photos and descriptions before the work can finish.",
                    "question": "Who will provide photos and descriptions?",
                    "priority": 4,
                    "choices": [
                        {
                            "label": "The client sends them",
                            "description": "The client gives photos and text for each product.",
                            "effect": "I wait for the content before the final check.",
                        },
                        {
                            "label": "I write them for the client",
                            "description": "I write the descriptions for the client to approve.",
                            "effect": "Writing becomes part of my work.",
                        },
                    ],
                },
                {
                    "category": "Payment methods",
                    "value": None,
                    "status": "missing",
                    "source_quote": None,
                    "reason": "Each payment method needs its own setup.",
                    "question": "Which payment methods must customers use?",
                    "priority": 3,
                    "choices": [
                        {
                            "label": "UPI and cards",
                            "description": "Common online payments in India.",
                            "effect": "One payment gateway can cover both.",
                        },
                        {
                            "label": "Cards only",
                            "description": "Credit and debit cards.",
                            "effect": "A simpler checkout.",
                        },
                        {
                            "label": "Online payment and cash on delivery",
                            "description": "Customers can also pay when the order arrives.",
                            "effect": "Orders need an extra status for cash on delivery.",
                        },
                    ],
                },
                {
                    "category": "Definition of done",
                    "value": None,
                    "status": "missing",
                    "source_quote": None,
                    "reason": "Both sides must agree on what counts as finished.",
                    "question": "What must work before you call it finished?",
                    "priority": 5,
                    "choices": [
                        {
                            "label": "A test order works from start to end",
                            "description": "A customer can pick a product, pay and see the order.",
                            "effect": "I check one full order before handover.",
                        },
                        {
                            "label": "The site is live on my domain",
                            "description": "The website runs on the client's own web address.",
                            "effect": "Domain setup is part of the work.",
                        },
                    ],
                },
            ],
        }
    )


def analyze(request_text: str) -> AnalysisReply:
    if not is_sample(request_text):
        raise DemoScopeError()
    return demo_reply()
