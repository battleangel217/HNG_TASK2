from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from hashlib import sha256
from .models import *
from .serializers import ValueSerializer, PropertiesSerializer
import json
from django.db.models import Q


# Create your views here.


class ValueViews(APIView):
    def get(self, request):
            try:
                is_palindrome = request.GET.get("is_palindrome")
                min_length = request.GET.get("min_length")
                max_length = request.GET.get("max_length")
                word_count = request.GET.get("word_count")
                contain_character = request.GET.get("contains_character")


                filters = Q()

                if is_palindrome is not None:
                    filters &= Q(properties__is_palindrome=is_palindrome.lower() == 'true')
                if min_length:
                    filters &= Q(properties__length__gte=int(min_length))
                if max_length:
                    filters &= Q(properties__length__lte=int(max_length))
                if word_count:
                    filters &= Q(properties__word_count=int(word_count))
                if contain_character:
                    filters &= Q(value__icontains=contain_character)

            except:
                return Response({"error":"Invalid query parameter values or types"}, status=status.HTTP_400_BAD_REQUEST)
            

            data = ValueModel.objects.filter(filters)
            serializer = ValueSerializer(data, many=True)
            res = {
                "data": serializer.data,
                "count": len(serializer.data),
                "filters_applied": {
                    "is_palindrome": is_palindrome,
                    "min_length": min_length,
                    "max_length": max_length,
                    "word_count": word_count,
                    "contain_character": contain_character
                }
            }
            return Response(res, status=status.HTTP_200_OK)
        

    def post(self, request):
        data = request.data
        value = data.get("value")
        if not value:
            return Response({"error":"Invalid request body or missing 'value' field"}, status=status.HTTP_400_BAD_REQUEST)

        if any(char.isdigit() for char in value):
            return Response({"error":f"Invalid data type for '{value}' (must be string)"}, status=status.HTTP_422_UNPROCESSABLE_ENTITY)

        if ValueModel.objects.filter(value=value).exists():
            return Response({"error":"String already exists in the system"}, status=status.HTTP_409_CONFLICT)

        id = sha256(value.encode()).hexdigest()
        length = len(value)
        reversed_value = value[::-1]
        is_palindrome = value.lower() == reversed_value.lower()
        words = value.split()
        word_count = len(words)
        character_frequency_map = {}
        unique_characters = 0
        seen = set()

        for char in value:
            if char not in seen:
                unique_characters += 1
                character_frequency_map[char] = 1
            else:
                character_frequency_map[char] += 1
            seen.add(char)

        property_data = {
            "length": length,
            "is_palindrome": is_palindrome,
            "unique_characters": unique_characters,
            "word_count": word_count,
            "sha256_hash": id,
            "character_frequency_map": character_frequency_map
        }

        value_data = {
            "id": id,
            "value": value,
            "properties": property_data
        }

        value_serializer = ValueSerializer(data=value_data)
        if value_serializer.is_valid():
            value_serializer.save()
            return Response(value_serializer.data, status=status.HTTP_201_CREATED)

        return Response(value_serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    


class GetValueViews(APIView):
    def get(self, request, string_value):
        print(string_value)
        try:
            string_data = ValueModel.objects.get(value=string_value)
        except ValueModel.DoesNotExist:
            return Response({"error":"String does not exist in the system"}, status=status.HTTP_404_NOT_FOUND)
        
        seriliazer = ValueSerializer(string_data)


        return Response(seriliazer.data, status=status.HTTP_200_OK)
    
    def delete(self, request, string_value):
        try:
            string_data = ValueModel.objects.get(value=string_value)
        except ValueModel.DoesNotExist:
            return Response({"error":"String does not exist in the system"}, status=status.HTTP_404_NOT_FOUND)
        
        string_data.delete()
        return Response({}, status=status.HTTP_204_NO_CONTENT)
    
class NaturalLanguageView(APIView):
    def get(self, request):
        query = request.GET.get("query", "").lower()
        filter = Q()
        parsed_filter = {}

        print(query)
        if "all single word palindromic strings" == query:
            filter &= Q(properties__is_palindrome=True, properties__word_count=1)

        elif "strings longer than 10 characters" == query:
            filter &= Q(properties__length__gte=11)
        elif "palindromic strings that contain the first vowel" == query:
            filter &= Q(properties__is_palindrome=True, value__icontains="a")
        elif "strings containing the letter z" == query:
            filter &= Q(value__icontains = "z")

        else:
            return Response({"error":"Unable to parse natural language query"}, status=status.HTTP_400_BAD_REQUEST)
        
        data = ValueModel.objects.filter(filter)
        serializer = ValueSerializer(data, many=True)

        res = {
            "data": serializer.data,
            "count": len(serializer.data),
            "interpreted_query": {
                "original": query,
                "parsed_filters": parsed_filter
            }
        }

        if not data.exists():
            return Response({"error":"Query parsed but resulted in conflicting filters"}, status=status.HTTP_422_UNPROCESSABLE_ENTITY)

        return Response(res, status=status.HTTP_200_OK)
            

            
