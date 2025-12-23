"""
Bộ Unit Test hoàn chỉnh cho module calculator.py
Sử dụng pytest framework với các test case bao phủ toàn diện
Yêu cầu: Cài đặt pytest trước khi chạy test
    pip install pytest
"""

try:
    import pytest
except ImportError:
    raise ImportError(
        "pytest chưa được cài đặt. Vui lòng chạy: pip install pytest"
    )

import math
import sys
from calculator import (
    add,
    subtract,
    multiply,
    divide,
    power,
    modulo,
    square_root,
    factorial,
)


# ============================================================================
# TEST CASES CHO HÀM ADD (Cộng)
# ============================================================================


class TestAdd:
    """Test class cho hàm add()"""

    @pytest.mark.parametrize(
        "a, b, expected",
        [
            # Test case cơ bản với số dương
            (2, 3, 5),
            (10, 20, 30),
            (100, 200, 300),
            # Test case với số âm
            (-5, -3, -8),
            (-10, 5, -5),
            (10, -5, 5),
            # Test case với số 0
            (0, 0, 0),
            (0, 5, 5),
            (5, 0, 5),
            # Test case với số thập phân
            (2.5, 3.7, 6.2),
            (-2.5, 3.7, 1.2),
            (0.1, 0.2, pytest.approx(0.3)),
            # Test case với giá trị lớn
            (1000000, 2000000, 3000000),
            (-1000000, -2000000, -3000000),
        ],
    )
    def test_add_basic(self, a, b, expected):
        """Test các trường hợp cộng cơ bản"""
        assert add(a, b) == expected

    def test_add_float_precision(self):
        """Test độ chính xác với số thập phân"""
        result = add(0.1, 0.2)
        assert result == pytest.approx(0.3)


# ============================================================================
# TEST CASES CHO HÀM SUBTRACT (Trừ)
# ============================================================================


class TestSubtract:
    """Test class cho hàm subtract()"""

    @pytest.mark.parametrize(
        "a, b, expected",
        [
            # Test case cơ bản với số dương
            (5, 3, 2),
            (10, 7, 3),
            (100, 50, 50),
            # Test case với số âm
            (-5, -3, -2),
            (-10, 5, -15),
            (10, -5, 15),
            # Test case với số 0
            (0, 0, 0),
            (5, 0, 5),
            (0, 5, -5),
            # Test case với số thập phân
            (5.5, 2.3, 3.2),
            (-5.5, 2.3, -7.8),
            (0.3, 0.1, pytest.approx(0.2)),
            # Test case với giá trị lớn
            (2000000, 1000000, 1000000),
            (-2000000, -1000000, -1000000),
        ],
    )
    def test_subtract_basic(self, a, b, expected):
        """Test các trường hợp trừ cơ bản"""
        assert subtract(a, b) == expected

    def test_subtract_negative_result(self):
        """Test kết quả âm khi số bị trừ nhỏ hơn số trừ"""
        assert subtract(3, 5) == -2


# ============================================================================
# TEST CASES CHO HÀM MULTIPLY (Nhân)
# ============================================================================


class TestMultiply:
    """Test class cho hàm multiply()"""

    @pytest.mark.parametrize(
        "a, b, expected",
        [
            # Test case cơ bản với số dương
            (2, 3, 6),
            (5, 4, 20),
            (10, 10, 100),
            # Test case với số âm
            (-2, 3, -6),
            (2, -3, -6),
            (-2, -3, 6),
            # Test case với số 0
            (0, 5, 0),
            (5, 0, 0),
            (0, 0, 0),
            # Test case với số thập phân
            (2.5, 4, 10.0),
            (3.5, 2.5, 8.75),
            (-2.5, 4, -10.0),
            # Test case với giá trị lớn
            (1000, 2000, 2000000),
            (-1000, 2000, -2000000),
        ],
    )
    def test_multiply_basic(self, a, b, expected):
        """Test các trường hợp nhân cơ bản"""
        assert multiply(a, b) == expected

    def test_multiply_by_one(self):
        """Test nhân với 1"""
        assert multiply(5, 1) == 5
        assert multiply(1, 5) == 5

    def test_multiply_by_zero(self):
        """Test nhân với 0"""
        assert multiply(100, 0) == 0
        assert multiply(0, 100) == 0


# ============================================================================
# TEST CASES CHO HÀM DIVIDE (Chia)
# ============================================================================


class TestDivide:
    """Test class cho hàm divide()"""

    @pytest.mark.parametrize(
        "a, b, expected",
        [
            # Test case cơ bản với số dương
            (6, 3, 2.0),
            (10, 2, 5.0),
            (15, 5, 3.0),
            # Test case với số âm
            (-6, 3, -2.0),
            (6, -3, -2.0),
            (-6, -3, 2.0),
            # Test case với số thập phân
            (5.5, 2.5, 2.2),
            (7.5, 2.5, 3.0),
            (-5.5, 2.5, -2.2),
            # Test case chia cho 1
            (10, 1, 10.0),
            (-10, 1, -10.0),
        ],
    )
    def test_divide_basic(self, a, b, expected):
        """Test các trường hợp chia cơ bản"""
        assert divide(a, b) == pytest.approx(expected)

    def test_divide_by_zero(self):
        """Test edge case: chia cho 0 - phải raise ValueError"""
        with pytest.raises(ValueError, match="Không thể chia cho 0"):
            divide(10, 0)

    def test_divide_zero_by_number(self):
        """Test chia 0 cho một số"""
        assert divide(0, 5) == 0.0
        assert divide(0, -5) == 0.0

    def test_divide_decimal_result(self):
        """Test kết quả chia là số thập phân"""
        result = divide(1, 3)
        assert result == pytest.approx(0.3333333333333333)

    def test_divide_very_small_numbers(self):
        """Test chia với số rất nhỏ"""
        result = divide(0.0001, 0.0001)
        assert result == pytest.approx(1.0)


# ============================================================================
# TEST CASES CHO HÀM POWER (Lũy thừa)
# ============================================================================


class TestPower:
    """Test class cho hàm power()"""

    @pytest.mark.parametrize(
        "a, b, expected",
        [
            # Test case cơ bản với số dương
            (2, 3, 8),
            (3, 2, 9),
            (5, 4, 625),
            (10, 2, 100),
            # Test case với số mũ 0
            (5, 0, 1),
            (10, 0, 1),
            (-5, 0, 1),
            # Test case với số mũ 1
            (5, 1, 5),
            (10, 1, 10),
            # Test case với số mũ âm
            (2, -1, 0.5),
            (4, -2, 0.0625),
            # Test case với cơ số âm
            (-2, 2, 4),
            (-2, 3, -8),
            # Test case với số thập phân
            (2.5, 2, 6.25),
            (4, 0.5, 2.0),
        ],
    )
    def test_power_basic(self, a, b, expected):
        """Test các trường hợp lũy thừa cơ bản"""
        assert power(a, b) == pytest.approx(expected)

    def test_power_zero_base(self):
        """Test lũy thừa với cơ số 0"""
        assert power(0, 5) == 0
        # 0^0 là trường hợp đặc biệt, có thể trả về 1 hoặc undefined
        # Trong Python, 0**0 = 1
        assert power(0, 0) == 1


# ============================================================================
# TEST CASES CHO HÀM MODULO (Chia lấy dư)
# ============================================================================


class TestModulo:
    """Test class cho hàm modulo()"""

    @pytest.mark.parametrize(
        "a, b, expected",
        [
            # Test case cơ bản với số dương
            (10, 3, 1),
            (15, 4, 3),
            (20, 5, 0),
            (7, 2, 1),
            # Test case với số âm
            (-10, 3, 2),  # Trong Python: -10 % 3 = 2
            (10, -3, -2),  # Trong Python: 10 % -3 = -2
            (-10, -3, -1),  # Trong Python: -10 % -3 = -1
            # Test case với số thập phân
            (10.5, 3, 1.5),
            (15.7, 4.2, pytest.approx(3.1)),
        ],
    )
    def test_modulo_basic(self, a, b, expected):
        """Test các trường hợp modulo cơ bản"""
        assert modulo(a, b) == pytest.approx(expected)

    def test_modulo_by_zero(self):
        """Test edge case: modulo cho 0 - phải raise ValueError"""
        with pytest.raises(ValueError, match="Không thể chia cho 0"):
            modulo(10, 0)

    def test_modulo_zero_dividend(self):
        """Test modulo với số bị chia là 0"""
        assert modulo(0, 5) == 0
        assert modulo(0, -5) == 0


# ============================================================================
# TEST CASES CHO HÀM SQUARE_ROOT (Căn bậc hai)
# ============================================================================


class TestSquareRoot:
    """Test class cho hàm square_root()"""

    @pytest.mark.parametrize(
        "a, expected",
        [
            # Test case cơ bản với số dương
            (4, 2.0),
            (9, 3.0),
            (16, 4.0),
            (25, 5.0),
            (100, 10.0),
            # Test case với số 0
            (0, 0.0),
            # Test case với số thập phân
            (2.25, 1.5),
            (6.25, 2.5),
        ],
    )
    def test_square_root_basic(self, a, expected):
        """Test các trường hợp căn bậc hai cơ bản"""
        assert square_root(a) == pytest.approx(expected)

    def test_square_root_negative_number(self):
        """Test edge case: căn bậc hai của số âm - phải raise ValueError"""
        with pytest.raises(ValueError, match="Không thể tính căn bậc hai của số âm"):
            square_root(-1)
        with pytest.raises(ValueError):
            square_root(-100)

    def test_square_root_decimal(self):
        """Test căn bậc hai của số thập phân"""
        result = square_root(2)
        assert result == pytest.approx(math.sqrt(2))

    def test_square_root_very_small_number(self):
        """Test căn bậc hai của số rất nhỏ"""
        result = square_root(0.0001)
        assert result == pytest.approx(0.01)


# ============================================================================
# TEST CASES CHO HÀM FACTORIAL (Giai thừa)
# ============================================================================


class TestFactorial:
    """Test class cho hàm factorial()"""

    @pytest.mark.parametrize(
        "n, expected",
        [
            # Test case cơ bản
            (0, 1),
            (1, 1),
            (2, 2),
            (3, 6),
            (4, 24),
            (5, 120),
            (6, 720),
            (7, 5040),
            (10, 3628800),
        ],
    )
    def test_factorial_basic(self, n, expected):
        """Test các trường hợp giai thừa cơ bản"""
        assert factorial(n) == expected

    def test_factorial_negative_number(self):
        """Test edge case: giai thừa của số âm - phải raise ValueError"""
        with pytest.raises(ValueError, match="Giai thừa chỉ áp dụng cho số không âm"):
            factorial(-1)
        with pytest.raises(ValueError):
            factorial(-10)

    def test_factorial_non_integer(self):
        """Test edge case: giai thừa của số không phải nguyên - phải raise ValueError"""
        with pytest.raises(ValueError, match="Giai thừa chỉ áp dụng cho số nguyên"):
            factorial(2.5)
        with pytest.raises(ValueError):
            factorial(3.7)
        with pytest.raises(ValueError):
            factorial(0.5)

    def test_factorial_large_number(self):
        """Test giai thừa với số lớn"""
        # Test với số lớn nhưng vẫn trong phạm vi xử lý
        result = factorial(12)
        assert result == 479001600


# ============================================================================
# TEST CASES TỔNG HỢP - EDGE CASES VÀ GIÁ TRỊ CỰC ĐẠI/CỰC TIỂU
# ============================================================================


class TestEdgeCases:
    """Test class cho các edge cases và giá trị cực đại/cực tiểu"""

    def test_max_integer_values(self):
        """Test với giá trị integer lớn nhất"""
        max_int = sys.maxsize
        assert add(max_int, 0) == max_int
        assert subtract(max_int, 0) == max_int
        assert multiply(max_int, 1) == max_int

    def test_min_integer_values(self):
        """Test với giá trị integer nhỏ nhất"""
        min_int = -sys.maxsize
        assert add(min_int, 0) == min_int
        assert subtract(min_int, 0) == min_int
        assert multiply(min_int, 1) == min_int

    def test_very_large_numbers(self):
        """Test với số rất lớn"""
        large_num = 1e10
        assert add(large_num, large_num) == 2e10
        assert multiply(large_num, 2) == 2e10

    def test_very_small_numbers(self):
        """Test với số rất nhỏ (gần 0)"""
        small_num = 1e-10
        assert add(small_num, small_num) == pytest.approx(2e-10)
        assert multiply(small_num, 2) == pytest.approx(2e-10)

    def test_floating_point_precision(self):
        """Test độ chính xác của số thập phân"""
        # Test với các số thập phân có thể gây lỗi làm tròn
        result1 = add(0.1, 0.2)
        assert result1 == pytest.approx(0.3)

        result2 = subtract(0.3, 0.1)
        assert result2 == pytest.approx(0.2)

        result3 = multiply(0.1, 3)
        assert result3 == pytest.approx(0.3)

    def test_multiple_operations_chain(self):
        """Test chuỗi nhiều phép toán"""
        # Test: (10 + 5) * 2 - 3
        result = subtract(multiply(add(10, 5), 2), 3)
        assert result == 27

        # Test: (20 / 4) + (3 * 2)
        result = add(divide(20, 4), multiply(3, 2))
        assert result == pytest.approx(11.0)


# ============================================================================
# TEST CASES CHO TYPE HANDLING
# ============================================================================


class TestTypeHandling:
    """Test class cho xử lý các kiểu dữ liệu"""

    def test_int_and_float_mixing(self):
        """Test trộn lẫn int và float"""
        assert add(5, 3.5) == 8.5
        assert subtract(10, 3.5) == 6.5
        assert multiply(2, 3.5) == 7.0
        assert divide(10, 2.5) == pytest.approx(4.0)

    def test_boolean_coercion(self):
        """Test với boolean (True = 1, False = 0)"""
        assert add(5, True) == 6
        assert add(5, False) == 5
        assert multiply(10, True) == 10
        assert multiply(10, False) == 0


# ============================================================================
# MAIN TEST RUNNER (Optional - để chạy trực tiếp)
# ============================================================================

if __name__ == "__main__":
    # Chạy pytest với verbose mode
    pytest.main([__file__, "-v", "--tb=short"])

