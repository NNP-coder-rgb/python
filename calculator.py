"""
Module Calculator - Cung cấp các hàm tính toán cơ bản
"""


def add(a, b):
    """
    Cộng hai số
    
    Args:
        a: Số thứ nhất
        b: Số thứ hai
    
    Returns:
        Tổng của a và b
    """
    return a + b


def subtract(a, b):
    """
    Trừ hai số
    
    Args:
        a: Số bị trừ
        b: Số trừ
    
    Returns:
        Hiệu của a và b
    """
    return a - b


def multiply(a, b):
    """
    Nhân hai số
    
    Args:
        a: Số thứ nhất
        b: Số thứ hai
    
    Returns:
        Tích của a và b
    """
    return a * b


def divide(a, b):
    """
    Chia hai số
    
    Args:
        a: Số bị chia
        b: Số chia
    
    Returns:
        Thương của a và b
    
    Raises:
        ValueError: Nếu b bằng 0
    """
    if b == 0:
        raise ValueError("Không thể chia cho 0")
    return a / b


def power(a, b):
    """
    Tính lũy thừa
    
    Args:
        a: Cơ số
        b: Số mũ
    
    Returns:
        a mũ b
    """
    return a ** b


def modulo(a, b):
    """
    Tính phép chia lấy dư
    
    Args:
        a: Số bị chia
        b: Số chia
    
    Returns:
        Số dư của phép chia a cho b
    
    Raises:
        ValueError: Nếu b bằng 0
    """
    if b == 0:
        raise ValueError("Không thể chia cho 0")
    return a % b


def square_root(a):
    """
    Tính căn bậc hai
    
    Args:
        a: Số cần tính căn
    
    Returns:
        Căn bậc hai của a
    
    Raises:
        ValueError: Nếu a < 0
    """
    if a < 0:
        raise ValueError("Không thể tính căn bậc hai của số âm")
    return a ** 0.5


def factorial(n):
    """
    Tính giai thừa
    
    Args:
        n: Số nguyên không âm
    
    Returns:
        Giai thừa của n
    
    Raises:
        ValueError: Nếu n < 0 hoặc n không phải số nguyên
    """
    if n < 0:
        raise ValueError("Giai thừa chỉ áp dụng cho số không âm")
    if not isinstance(n, int):
        raise ValueError("Giai thừa chỉ áp dụng cho số nguyên")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

