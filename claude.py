import anthropic


def get_challenge_data():
    client = anthropic.Anthropic()

    seeded_session = client.beta.sessions.create(
        agent="agent_01JjJW8uAyEq34MXUBUAQa9P",
        environment_id="env_01KLEHdSL1mtu8XXBadcN9Ft",
        initial_events=[
            {
                "type": "user.message",
                "content": [
                    {"type": "text", "text": "no skills at this time."}
                ],
            },
        ],
    )

    response = ""

    with client.beta.sessions.events.stream(seeded_session.id) as stream:
        for event in stream:

            if event.type == "agent.message":
                for block in event.content:
                    if block.type == "text":
                        response += block.text

            elif event.type == "session.status_idle":
                break

    return response
