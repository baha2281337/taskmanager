from rest_framework import serializers


class MockLoginSerializer(serializers.Serializer):
    login = serializers.CharField()
    password = serializers.CharField()