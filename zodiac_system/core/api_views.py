from rest_framework import viewsets, status, permissions
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.contrib.auth.models import User
from django.utils import timezone
from .models import AutomationTask, QuoteHistory, AutomationLog
from .serializers import (
    UserSerializer, UserRegistrationSerializer,
    AutomationTaskSerializer, QuoteHistorySerializer, AutomationLogSerializer,
    ZodiacCalculatorSerializer, ZodiacResultSerializer,
    CipherSerializer, CipherResultSerializer,
    QRCodeSerializer, QRCodeResultSerializer,
    UnmotivationalQuoteSerializer
)
from .utils.zodiac_calculator import get_zodiac_sign, get_zodiac_info
from .utils.ciphers import atbash_encrypt, atbash_decrypt, caesar_encrypt, caesar_decrypt, vigenere_encrypt, vigenere_decrypt
from .utils.qrcode_gen import generate_qr
from .utils.unmotivational import get_unmotivational


class UserViewSet(viewsets.ModelViewSet):
    """API endpoint for users"""
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Regular users can only see their own profile
        if self.request.user.is_staff:
            return User.objects.all()
        return User.objects.filter(id=self.request.user.id)

    @action(detail=False, methods=['get'])
    def me(self, request):
        """Get current user profile"""
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)


class AutomationTaskViewSet(viewsets.ModelViewSet):
    """API endpoint for automation tasks"""
    queryset = AutomationTask.objects.all()
    serializer_class = AutomationTaskSerializer
    permission_classes = [IsAuthenticated]


class QuoteHistoryViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for quote history (read-only)"""
    queryset = QuoteHistory.objects.all().order_by('-generated_at')
    serializer_class = QuoteHistorySerializer
    permission_classes = [IsAuthenticated]


class AutomationLogViewSet(viewsets.ReadOnlyModelViewSet):
    """API endpoint for automation logs (read-only)"""
    queryset = AutomationLog.objects.all().order_by('-timestamp')
    serializer_class = AutomationLogSerializer
    permission_classes = [IsAuthenticated]


@api_view(['POST'])
@permission_classes([AllowAny])
def register_api(request):
    """API endpoint for user registration"""
    serializer = UserRegistrationSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        return Response({
            'message': 'User created successfully',
            'user': UserSerializer(user).data
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def zodiac_calculator_api(request):
    """API endpoint for zodiac calculator"""
    if request.method == 'GET':
        # Return API documentation for GET requests
        return Response({
            'message': 'Zodiac Calculator API',
            'description': 'Calculate zodiac sign based on birth date',
            'usage': 'Send a POST request with month and day',
            'method': 'POST',
            'endpoint': '/api/zodiac/',
            'request_format': {
                'month': 'integer (1-12) - Required',
                'day': 'integer (1-31) - Required'
            },
            'example_request': {
                'month': 5,
                'day': 15
            },
            'example_response': {
                'month': 5,
                'day': 15,
                'zodiac_sign': 'Taurus',
                'zodiac_info': {
                    'element': 'Earth',
                    'ruling_planet': 'Venus',
                    'date_range': 'April 20 - May 20',
                    'traits': ['Reliable', 'Patient', 'Practical'],
                    'strengths': ['Dependable', 'Artistic', 'Loyal'],
                    'weaknesses': ['Stubborn', 'Possessive', 'Uncompromising'],
                    'compatibility': ['Cancer', 'Virgo', 'Capricorn'],
                    'lucky_numbers': [2, 6, 9],
                    'lucky_colors': ['Green', 'Pink']
                }
            },
            'how_to_test': 'Click the POST button, then enter JSON in the Content field like: {"month": 5, "day": 15}'
        })
    
    # Handle POST request
    serializer = ZodiacCalculatorSerializer(data=request.data)
    if serializer.is_valid():
        month = serializer.validated_data['month']
        day = serializer.validated_data['day']
        
        zodiac_sign = get_zodiac_sign(month, day)
        zodiac_info = get_zodiac_info(zodiac_sign)
        
        # Return the zodiac info directly without additional validation
        return Response({
            'month': month,
            'day': day,
            'zodiac_sign': zodiac_sign,
            'zodiac_info': zodiac_info
        })
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def atbash_cipher_api(request):
    """API endpoint for Atbash cipher"""
    if request.method == 'GET':
        return Response({
            'message': 'Atbash Cipher API',
            'description': 'Encrypt or decrypt text using Atbash cipher',
            'method': 'POST',
            'endpoint': '/api/cipher/atbash/',
            'request_format': {
                'text': 'string (required)',
                'operation': 'encrypt or decrypt (default: encrypt)'
            },
            'example_request': {
                'text': 'Hello World',
                'operation': 'encrypt'
            }
        })
    
    serializer = CipherSerializer(data=request.data)
    if serializer.is_valid():
        text = serializer.validated_data['text']
        operation = serializer.validated_data.get('operation', 'encrypt')
        
        if operation == 'encrypt':
            result_text = atbash_encrypt(text)
        else:
            result_text = atbash_decrypt(text)
        
        result_data = {
            'original_text': text,
            'result_text': result_text,
            'cipher_type': 'atbash',
            'operation': operation,
            'key_used': None
        }
        
        result_serializer = CipherResultSerializer(data=result_data)
        if result_serializer.is_valid():
            return Response(result_serializer.data)
        return Response(result_serializer.errors, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def caesar_cipher_api(request):
    """API endpoint for Caesar cipher"""
    if request.method == 'GET':
        return Response({
            'message': 'Caesar Cipher API',
            'description': 'Encrypt or decrypt text using Caesar cipher',
            'method': 'POST',
            'endpoint': '/api/cipher/caesar/',
            'request_format': {
                'text': 'string (required)',
                'key': 'number (shift value, default: 3)',
                'operation': 'encrypt or decrypt (default: encrypt)'
            },
            'example_request': {
                'text': 'Hello World',
                'key': '5',
                'operation': 'encrypt'
            }
        })
    
    serializer = CipherSerializer(data=request.data)
    if serializer.is_valid():
        text = serializer.validated_data['text']
        operation = serializer.validated_data.get('operation', 'encrypt')
        key = serializer.validated_data.get('key', '')
        
        try:
            shift = int(key) if key else 3
        except ValueError:
            return Response({'key': 'Key must be a number for Caesar cipher'}, status=status.HTTP_400_BAD_REQUEST)
        
        if operation == 'encrypt':
            result_text = caesar_encrypt(text, shift)
        else:
            result_text = caesar_decrypt(text, shift)
        
        result_data = {
            'original_text': text,
            'result_text': result_text,
            'cipher_type': 'caesar',
            'operation': operation,
            'key_used': str(shift)
        }
        
        result_serializer = CipherResultSerializer(data=result_data)
        if result_serializer.is_valid():
            return Response(result_serializer.data)
        return Response(result_serializer.errors, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def vigenere_cipher_api(request):
    """API endpoint for Vigenère cipher"""
    if request.method == 'GET':
        return Response({
            'message': 'Vigenère Cipher API',
            'description': 'Encrypt or decrypt text using Vigenère cipher',
            'method': 'POST',
            'endpoint': '/api/cipher/vigenere/',
            'request_format': {
                'text': 'string (required)',
                'key': 'string (required, keyword for cipher)',
                'operation': 'encrypt or decrypt (default: encrypt)'
            },
            'example_request': {
                'text': 'Hello World',
                'key': 'SECRET',
                'operation': 'encrypt'
            }
        })
    
    serializer = CipherSerializer(data=request.data)
    if serializer.is_valid():
        text = serializer.validated_data['text']
        operation = serializer.validated_data.get('operation', 'encrypt')
        key = serializer.validated_data.get('key', 'KEY')
        
        if not key:
            return Response({'key': 'Key is required for Vigenère cipher'}, status=status.HTTP_400_BAD_REQUEST)
        
        if operation == 'encrypt':
            result_text = vigenere_encrypt(text, key)
        else:
            result_text = vigenere_decrypt(text, key)
        
        result_data = {
            'original_text': text,
            'result_text': result_text,
            'cipher_type': 'vigenere',
            'operation': operation,
            'key_used': key
        }
        
        result_serializer = CipherResultSerializer(data=result_data)
        if result_serializer.is_valid():
            return Response(result_serializer.data)
        return Response(result_serializer.errors, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'POST'])
@permission_classes([AllowAny])
def qrcode_generator_api(request):
    """API endpoint for QR code generation"""
    if request.method == 'GET':
        return Response({
            'message': 'QR Code Generator API',
            'description': 'Generate QR codes from text',
            'method': 'POST',
            'endpoint': '/api/qrcode/',
            'request_format': {
                'text': 'string (required)',
                'filename': 'string (optional, default: qrcode)'
            },
            'example_request': {
                'text': 'https://example.com',
                'filename': 'my_qrcode'
            }
        })
    
    serializer = QRCodeSerializer(data=request.data)
    if serializer.is_valid():
        text = serializer.validated_data['text']
        filename = serializer.validated_data.get('filename', 'qrcode')
        
        try:
            qr_path = generate_qr(text, filename)
            result_data = {
                'success': True,
                'message': 'QR code generated successfully',
                'qr_code_url': f'/media/{qr_path}',
                'filename': filename
            }
        except Exception as e:
            result_data = {
                'success': False,
                'message': str(e),
                'qr_code_url': None,
                'filename': filename
            }
        
        result_serializer = QRCodeResultSerializer(data=result_data)
        if result_serializer.is_valid():
            return Response(result_serializer.data)
        return Response(result_serializer.errors, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([AllowAny])
def unmotivational_quote_api(request):
    """API endpoint for unmotivational quotes"""
    try:
        quote = get_unmotivational()
        result_data = {
            'quote': quote,
            'image_url': None,
            'generated_at': timezone.now()
        }
        
        serializer = UnmotivationalQuoteSerializer(data=result_data)
        if serializer.is_valid():
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    except Exception as e:
        return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET'])
@permission_classes([AllowAny])
def api_root(request):
    """API root endpoint with available endpoints"""
    return Response({
        'message': 'AstroCrypt Security System REST API',
        'version': '1.0',
        'endpoints': {
            'authentication': {
                'register': '/api/register/',
                'login': '/api/auth/login/',
                'logout': '/api/auth/logout/',
                'me': '/api/users/me/',
            },
            'users': '/api/users/',
            'zodiac': '/api/zodiac/',
            'ciphers': {
                'atbash': '/api/cipher/atbash/',
                'caesar': '/api/cipher/caesar/',
                'vigenere': '/api/cipher/vigenere/',
            },
            'qrcode': '/api/qrcode/',
            'unmotivational': '/api/unmotivational/',
            'automation': {
                'tasks': '/api/automation/tasks/',
                'logs': '/api/automation/logs/',
                'history': '/api/automation/history/',
            }
        },
        'documentation': '/api/docs/',
    })
