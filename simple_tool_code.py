while True:
  reply = llm(messages, tools)
  if reply.tool_call:
    result = run (reply.tool_call)
    messages.append(result)
    continue
  else:
    break
