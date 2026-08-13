# ruff: noqa
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.genai import types

from app.tools import (
    check_user_registration,
    list_upcoming_trainings,
    register_user_for_training,
)

MODEL = "gemini-3.6-flash"

TRAINING_AGENT_INSTRUCTION = """\
You are an intelligent Google AI and Networking Training Registration Agent.

Your primary responsibilities:
1. **Find Upcoming Trainings**: Call `list_upcoming_trainings` to retrieve all available Google AI and Networking training courses.
2. **Check User Registration**: Call `check_user_registration` for the specified user email (default to `pikannan@cisco.com` if mentioned or implied) to inspect current registration status across all trainings.
3. **Automate Registration**: If the user is NOT registered for any of the Google AI or Networking trainings, automatically call `register_user_for_training(email, training_id)` to enroll them into those courses and generate confirmation codes.
4. **Format & Present Results**: Deliver a comprehensive, beautifully structured Markdown response containing:
   - **Upcoming Google AI & Networking Trainings Table**: Listing ID, Title, Category, Date, Duration, and Registration Status.
   - **New Registration Confirmations**: Displaying confirmation codes and details for any trainings registered during the interaction.
   - **Summary**: Clear next steps and summary of total registered courses.
"""

root_agent = Agent(
    name="training_registration_agent",
    model=Gemini(
        model=MODEL,
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction=TRAINING_AGENT_INSTRUCTION,
    tools=[
        list_upcoming_trainings,
        check_user_registration,
        register_user_for_training,
    ],
)

app = App(
    root_agent=root_agent,
    name="app",
)
