import qrcode
import os
from django.conf import settings

def generate_qr(text, filename):
    img = qrcode.make(text)
    # Ensure media directory exists
    media_dir = os.path.join(settings.BASE_DIR, 'media')
    os.makedirs(media_dir, exist_ok=True)
    
    # Create full path to the file
    filename_with_ext = f"{filename}.png"
    full_path = os.path.join(media_dir, filename_with_ext)
    
    # Save the image
    img.save(full_path)
    
    # Return the relative path for URL generation
    return f"media/{filename_with_ext}"
