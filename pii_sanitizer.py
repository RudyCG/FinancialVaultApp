import re

class PIISanitizer:
    def __init__(self):
        self.patterns = {
            'phone': r'(?:\(\d{3}\)\s?|\d{3}[-. ])\d{3}[-. ]\d{4}',
            'email': r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',
            'SSN': r'\d{3}[- ]\d{2}[- ]\d{4}'
        }

    def mask_text(self, text):
        sanitized = re.sub(self.patterns['phone'], '[MASKED_PHONE]', text)
        sanitized = re.sub(self.patterns['email'], '[MASKED_EMAIL]', sanitized)
        sanitized = re.sub(self.patterns['SSN'], '[MASKED_SSN]', sanitized)
        return sanitized