# Platform Adaptation

Treat these as conditional structure patterns, not compatibility claims. A platform name alone is not evidence that a feature, tool, model, input mode, limit, or integration is available. Apply a pattern only when the platform is named or clearly implied, and condition every capability on information supplied by the user or observed in the current context. When capabilities are unknown, keep the prompt portable and describe the needed input or action without naming a tool.

## Provider-neutral or default

- Put all instructions in one self-contained prompt.
- Refer to source material generically as supplied text, files, images, links, or repository context.
- Request a structured result and an explicit fallback for missing or unreadable inputs.
- When image output is requested and the generator's supported sizes are unknown, use `Output size: [SUPPORTED OUTPUT SIZE]; aspect ratio: [RATIO]`. Express render quality through observable geometry, materials, lighting, composition, and artifact checks.
- When the user explicitly requests maximum resolution or size, use `Output size: [LARGEST SUPPORTED DIMENSIONS]`.

## ChatGPT and OpenAI API

- When the user's interface supports role-separated messages, place stable behavior and constraints in the system or developer message and the specific task and data in the user message.
- When only one input is available, combine those elements into one prompt.
- Mention browsing, file analysis, code execution, image input, structured output, or function calling only when that capability is supplied or observed. Describe schemas rather than inventing function names.

## Claude

- Separate instructions from long source material with clear headings or delimiters.
- Refer to artifacts, tools, files, projects, extended thinking, or web access only when supplied or observed.
- Define the desired artifact or response format directly; do not assume a special interface exists.

## Gemini

- Identify each image, audio, video, document, or text input by its supplied label when multimodal input is available.
- Specify how evidence from different inputs should be combined.
- Refer to tools, retrieval, code execution, or structured output only when supplied or observed.

## DeepSeek and Qwen

- Default to the provider-neutral structure.
- Add role separation, tools, files, images, long-context handling, or structured-output constraints only when those capabilities are supplied or observed.

## Codex and GitHub Copilot

- When repository context is available, identify the target files, relevant symbols, constraints, and verification commands.
- Require preservation of unrelated changes and evidence from tests, diagnostics, or diffs appropriate to the task.
- When repository access, terminal use, edit access, or a specific integration is not established, request pasted context or express actions generically.

## Unknown platforms

- Use the provider-neutral structure.
- Ask one focused question only when a missing capability materially changes the prompt; otherwise use a placeholder such as `[AVAILABLE TOOLS]` or `[INPUT FORMAT]`.
- Express desired outcomes and observable checks instead of model versions, context-window sizes, hidden reasoning, resolution slogans, or invented tool names.
