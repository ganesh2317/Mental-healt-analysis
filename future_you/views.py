from django.http import JsonResponse
import google.generativeai as genai

def future_you_chat(request):
    if request.method == "POST":
        user_input = request.POST.get("message")
        
        # Configure Gemini directly
        genai.configure(api_key="AIzaSyDOVdl4-Pskmrbdxsq8CLSE61DqSCPqMXo")

        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(user_input)

        return JsonResponse({"reply": response.text})
