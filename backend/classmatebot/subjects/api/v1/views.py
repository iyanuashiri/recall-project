from typing import override
from rest_framework import generics, permissions, status

from classmatebot.subjects.models import Subject, Topic
from classmatebot.subjects.api.v1.serializers import SubjectSerializer, SubjectReadSerializer, TopicSerializer, TopicReadSerializer


class SubjectListCreateView(generics.ListCreateAPIView):
    queryset = Subject.objects.all()
    permission_classes = (permissions.IsAuthenticated,)

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return SubjectReadSerializer
        return SubjectSerializer


class SubjectRetrieveUpdateView(generics.RetrieveUpdateAPIView):
    queryset = Subject.objects.all()
    serializer_class = SubjectReadSerializer
    permission_classes = (permissions.IsAuthenticated,)


class TopicListCreateView(generics.ListCreateAPIView):
    queryset = Topic.objects.all()
    permission_classes = (permissions.IsAuthenticated,)

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return TopicReadSerializer
        return TopicSerializer


class TopicRetrieveUpdateView(generics.RetrieveUpdateAPIView):
    queryset = Topic.objects.all()
    serializer_class = TopicReadSerializer
    permission_classes = (permissions.IsAuthenticated,)

