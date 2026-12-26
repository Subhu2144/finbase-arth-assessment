# ARTH submission checklist
- Repository: https://github.com/Subhu2144/finbase-arth-assessment (public for reviewer access with candidate authorization).
- Live application URL: https://finbase-arth-assessment.onrender.com/ (browser verified)
- Explanation video URL: https://finbase-arth-assessment.onrender.com/sources/FinBase_ARTH_Explanation.mp4 (under 5 minutes; synthesized narration; actual app screenshots; verify availability after redeploy). Review the video before submission.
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
Live application: https://finbase-arth-assessment.onrender.com/
Explanation video: https://finbase-arth-assessment.onrender.com/sources/FinBase_ARTH_Explanation.mp4
API documentation: https://finbase-arth-assessment.onrender.com/docs

The repository includes source code, setup instructions, system architecture and evaluation results.

Thank you for the opportunity.
Regards,
Shubham Kailas Ambhore
