# ARTH submission checklist
- Repository: https://github.com/Subhu2144/finbase-arth-assessment (private; grant reviewers access or obtain approval to make public).
- Live application URL: PENDING — deploy and verify.
- Explanation video URL: PENDING — record your own explanation using VIDEO_GUIDE.md and set reviewer access.
- API documentation URL: append /docs to the deployed application URL.
- Set GEMINI_API_KEY in the host environment (never in the repository). Validate LLM generation and citations before submission.
- Attach this ZIP only if asked; it does not replace the three required links.
- Verify that employer-provided documents can be made available as part of the public demo. Do not publish them separately without authorization.

## Deployment settings
Create a Python web service from the GitHub repository using a free plan, if available.
Build: pip install -r requirements.txt
Start: uvicorn app:app --host 0.0.0.0 --port $PORT
Set environment variable GEMINI_API_KEY securely; optionally GEMINI_MODEL.
Check /health, /docs, the six example questions, PDF sources, and an unsupported question.
After deployment copy the actual public URL, record a short video, then reply to the assessment email.

## Draft submission email (complete the placeholders before sending)
Dear Hiring Team,

Please find my FinTech Customer Support Assistant assessment submission below.

GitHub repository: https://github.com/Subhu2144/finbase-arth-assessment
Live application: [verified public application URL]
Explanation video: [reviewer-accessible video URL]
API documentation: [live application URL]/docs

The repository includes source code, setup instructions, system architecture and evaluation results.

Thank you for the opportunity.
Regards,
Shubham Kailas Ambhore
