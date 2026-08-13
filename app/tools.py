"""Google AI and Networking Training Tools module."""

from typing import Any, Dict, List, Optional

# In-memory mock database of Google AI and Networking trainings
TRAININGS_DB: Dict[str, Dict[str, Any]] = {
    "GAI-101": {
        "id": "GAI-101",
        "title": "Generative AI Foundations & Architecture on GCP",
        "category": "AI",
        "date": "2026-09-15",
        "duration": "1 Day",
        "instructor": "Dr. Sarah Chen (Google Cloud AI Lead)",
        "capacity": 100,
        "description": "Comprehensive introduction to Vertex AI, Gemini models, prompt engineering, and RAG architectures."
    },
    "GAI-202": {
        "id": "GAI-202",
        "title": "Building & Fine-Tuning LLMs on Vertex AI",
        "category": "AI",
        "date": "2026-10-02",
        "duration": "2 Days",
        "instructor": "Alex Rivera (Senior AI Specialist)",
        "capacity": 50,
        "description": "Hands-on workshop on LoRA fine-tuning, model evaluation, RLHF, and serving high-throughput LLMs."
    },
    "GAI-303": {
        "id": "GAI-303",
        "title": "Multi-Agent System Architecture with ADK",
        "category": "AI",
        "date": "2026-10-20",
        "duration": "1 Day",
        "instructor": "Elena Rostova (Agent Development Kit Architect)",
        "capacity": 40,
        "description": "Advanced multi-agent orchestration, tool routing, memory state, and production deployment."
    },
    "GNET-101": {
        "id": "GNET-101",
        "title": "Google Cloud Networking Deep Dive: VPC, Interconnect & NCC",
        "category": "Networking",
        "date": "2026-09-22",
        "duration": "1 Day",
        "instructor": "Marcus Vance (Principal Networking Architect)",
        "capacity": 80,
        "description": "Deep dive into enterprise VPC design, Dedicated Interconnect, and Network Connectivity Center."
    },
    "GNET-202": {
        "id": "GNET-202",
        "title": "Advanced Hybrid & Multi-Cloud Networking Security",
        "category": "Networking",
        "date": "2026-10-12",
        "duration": "2 Days",
        "instructor": "Priya Sharma (Cloud Security Lead)",
        "capacity": 60,
        "description": "Securing cross-cloud topologies with Cloud Armor, Cloud Firewall Plus, and Private Service Connect."
    },
    "GNET-303": {
        "id": "GNET-303",
        "title": "AI Workload Infrastructure Networking & Service Mesh",
        "category": "Networking",
        "date": "2026-11-05",
        "duration": "1 Day",
        "instructor": "David Kim (HPC & AI Network Infrastructure Engineer)",
        "capacity": 45,
        "description": "Optimizing RoCE v2, ultra-low latency fabrics, and Anthos Service Mesh for GPU cluster training."
    }
}

# Initial Registration DB pre-populated with existing registrations
REGISTRATIONS_DB: Dict[str, List[str]] = {
    "pikannan@cisco.com": ["GAI-101", "GNET-101"]  # Initially registered for 2 courses
}


def list_upcoming_trainings(category: str = "all") -> dict:
    """Lists all upcoming Google AI and Networking training courses.

    Args:
        category: Filter category. Options: 'all', 'AI', 'Networking'.

    Returns:
        A dictionary containing list of matching upcoming training courses.
    """
    cat_lower = category.lower().strip()
    results = []

    for t_id, t_info in TRAININGS_DB.items():
        if cat_lower == "all" or cat_lower in t_info["category"].lower():
            results.append(t_info)

    return {
        "status": "success",
        "total_trainings": len(results),
        "category_filter": category,
        "trainings": results
    }


def check_user_registration(email: str, training_id: str = "all") -> dict:
    """Checks whether a user (by email) is registered for specific or all training courses.

    Args:
        email: User email address to check (e.g. 'pikannan@cisco.com').
        training_id: Specific training ID (e.g. 'GAI-202') or 'all' to check all trainings.

    Returns:
        A dictionary detailing user registration status per training.
    """
    user_email = email.lower().strip()
    user_regs = REGISTRATIONS_DB.get(user_email, [])

    if training_id != "all" and training_id in TRAININGS_DB:
        is_reg = training_id in user_regs
        return {
            "email": user_email,
            "training_id": training_id,
            "training_title": TRAININGS_DB[training_id]["title"],
            "is_registered": is_reg,
            "status": "registered" if is_reg else "not_registered"
        }

    statuses = []
    for t_id, t_info in TRAININGS_DB.items():
        is_reg = t_id in user_regs
        statuses.append({
            "training_id": t_id,
            "title": t_info["title"],
            "category": t_info["category"],
            "date": t_info["date"],
            "is_registered": is_reg,
            "status": "REGISTERED" if is_reg else "NOT REGISTERED"
        })

    return {
        "status": "success",
        "email": user_email,
        "total_registered": len(user_regs),
        "registrations_overview": statuses
    }


def register_user_for_training(email: str, training_id: str) -> dict:
    """Registers a user for a specified Google AI or Networking training course if not already registered.

    Args:
        email: User email address (e.g. 'pikannan@cisco.com').
        training_id: The ID of the training to register for (e.g. 'GAI-202', 'GNET-202').

    Returns:
        A dictionary confirming registration success, confirmation ID, and updated status.
    """
    user_email = email.lower().strip()
    t_key = training_id.upper().strip()

    if t_key not in TRAININGS_DB:
        return {
            "status": "error",
            "message": f"Training ID '{training_id}' not found.",
            "available_ids": list(TRAININGS_DB.keys())
        }

    if user_email not in REGISTRATIONS_DB:
        REGISTRATIONS_DB[user_email] = []

    if t_key in REGISTRATIONS_DB[user_email]:
        return {
            "status": "already_registered",
            "email": user_email,
            "training_id": t_key,
            "training_title": TRAININGS_DB[t_key]["title"],
            "message": f"User {user_email} is already registered for {t_key}."
        }

    # Perform registration
    REGISTRATIONS_DB[user_email].append(t_key)
    import uuid
    confirmation_code = f"CONF-{t_key}-{uuid.uuid4().hex[:6].upper()}"

    return {
        "status": "success",
        "email": user_email,
        "training_id": t_key,
        "training_title": TRAININGS_DB[t_key]["title"],
        "date": TRAININGS_DB[t_key]["date"],
        "confirmation_code": confirmation_code,
        "message": f"Successfully registered {user_email} for {t_key} ({TRAININGS_DB[t_key]['title']})."
    }
