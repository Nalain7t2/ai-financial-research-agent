import time
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .serializers import FinancialAgentRequestSerializer
from .services import run_financial_research_agent


class FinancialAgentView(APIView):
    """POST /api/agent/run/

    Executes autonomous financial agent and returns thought trace + final
    report.
    """

    def post(self, request):
        serializer = FinancialAgentRequestSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(
                {"success": False, "errors": serializer.errors},
                status=status.HTTP_400_BAD_REQUEST,
            )

        query = serializer.validated_data["query"]

        start_time = time.time()
        try:
            result = run_financial_research_agent(user_query=query)
            duration = round(time.time() - start_time, 2)
            result["execution_time_seconds"] = duration
            return Response(result, status=status.HTTP_200_OK)

        except Exception as e:
            return Response(
                {
                    "success": False,
                    "error": f"Agent runtime failed: {str(e)}",
                },
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )