from rest_framework import serializers


class FinancialAgentRequestSerializer(serializers.Serializer):
    query = serializers.CharField(
        required=True,
        max_length=1000,
        trim_whitespace=True,
        error_messages={
            "blank": "Query cannot be empty.",
            "required": "Query is required.",
        },
    )