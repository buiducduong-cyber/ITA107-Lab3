#Bài 1
#Hàm 1: Tìm hoán vị
def permutations(nums):
    result = []
    def backtrack(path, remaining):
        # Base case: Đã chọn đủ n số
        if len(path) == len(nums):
            result.append(path.copy()) # QUAN TRỌNG: phải copy!
            return
        # Thử từng số còn lại
        for i in range(len(remaining)):
            # CHOOSE: Chọn remaining[i]
            path.append(remaining[i])
 
            # EXPLORE: Đệ quy với các số còn lại (bỏ số vừa chọn)
            new_remaining = remaining[:i] + remaining[i+1:]
            backtrack(path, new_remaining)
        
        # UNCHOOSE: Quay lui
        path.pop()
 
    backtrack([], nums)
    return result
# Test
print("=== Test Permutations ===")
result1 = permutations([1, 2, 3])
print(f"Hoán vị của [1,2,3]: {result1}")
print(f"Số hoán vị: {len(result1)}") # Kỳ vọng: 6 (= 3!)
result2 = permutations([1, 2])
print(f"\nHoán vị của [1,2]: {result2}")
print(f"Số hoán vị: {len(result2)}") # Kỳ vọng: 2 (= 2!)

#Hàm 2: Tìm tổ hợp
def combinations(nums, k):
    result = []
    def backtrack(start, path):
        # Base case: Đã chọn đủ k số
        if len(path) == k:
            result.append(path.copy()) 
            return
        # Thử từng số bắt đầu từ 'start'
        for i in range(start, len(nums)):
            # CHOOSE: Chọn nums[i]
            path.append(nums[i])
 
            # EXPLORE: Đệ quy với các số tiếp theo (bắt đầu từ i+1)
            backtrack(i + 1, path)
        
            # UNCHOOSE: Quay lui
            path.pop()
 
    backtrack(0, [])
    return result

# Test
print("\n=== Test Combinations ===")
result1 = combinations([1, 2, 3, 4], 2)
print(f"Tổ hợp 2 từ [1,2,3,4]: {result1}")
print(f"Số tổ hợp: {len(result1)}") # Kỳ vọng: 6 (C(4,2) = 6)
result2 = combinations([1, 2, 3], 2)
print(f"\nTổ hợp 2 từ [1,2,3]: {result2}")
print(f"Số tổ hợp: {len(result2)}") # Kỳ vọng: 3 (C(3,2) = 3)

#Hàm 3: Tìm tập con
def subsets(nums):
    result = []
    def backtrack(start, path):
        # Mỗi đường dẫn đều là một tập con hợp lệ
        result.append(path.copy())
        # Thử từng số bắt đầu từ 'start'
        for i in range(start, len(nums)):
            # CHOOSE: Chọn nums[i]
            path.append(nums[i])
 
            # EXPLORE: Đệ quy với các số tiếp theo (bắt đầu từ i+1)
            backtrack(i + 1, path)
        
            # UNCHOOSE: Quay lui
            path.pop()
 
    backtrack(0, [])
    return result

# Test
print("\n=== Test Subsets ===")
result1 = subsets([1, 2, 3])
print(f"Tập con của [1,2,3]: {result1}")
print(f"Số tập con: {len(result1)}") # Kỳ vọng: 8 (= 2^3)
result2 = subsets([1, 2])
print(f"\nTập con của [1,2]: {result2}")
print(f"Số tập con: {len(result2)}") # Kỳ vọng: 4 (= 2^2)

#Hàm 4: In tất cả chuỗi nhị phân có độ dài n
def binary_strings(n):
    result = []
    def backtrack(path):
        # Base case: Đã tạo đủ n ký tự
        if len(path) == n:
            result.append(''.join(path)) 
            return
        # CHOOSE: Thêm '0' hoăc '1'
        for choice in ['0', '1']:
            path.append(choice)
 
            # EXPLORE: Đệ quy tiếp tục xây dựng chuỗi
            backtrack(path)
   
            path.pop() # UNCHOOSE
 
    backtrack([])
    return result

# Test
print("\n=== Test Binary Strings ===")
result1 = binary_strings(3)
print(f"Chuỗi nhị phân độ dài 3: {result1}")
print(f"Số chuỗi: {len(result1)}") # Kỳ vọng: 8 (= 2^3)
result2 = binary_strings(2)
print(f"\nChuỗi nhị phân độ dài 2: {result2}")
print(f"Số chuỗi: {len(result2)}") # Kỳ vọng: 4 (= 2^2)

#Bài 2: N-Queens
#Phần A: Kiểm tra xem một vị trí có hợp lệ không
def is_safe(board, row, col, n):
    #Kiểm tra tất cả hàng trước đó
    for prev_row in range(row):
        prev_col = board[prev_row]
        if prev_col == col or abs(prev_col - col) == abs(prev_row - row):
            return False
    return True

def print_board(board, n):
    for row in range(n):
        line = ""
        for col in range(n):
            if board[row] == col:
                line += "Q "
            else:
                line += ". "
        print(line)
    print()
#Phần B: N-Queens với không pruning
class Counter:
    def __init__(self):
        self.total_calls = 0
        self.solutions = 0
    def report(self):
        print(f"Tổng số lần gọi hàm: {self.total_calls}")
        print(f"Số giải pháp tìm được: {self.solutions}")

def solve_n_queens_no_pruning(n, counter):
    counter = Counter()
    result = []
    board = []
    def backtrack(row):
        counter.total_calls += 1
        if row == n:
            result.append(board.copy())
            counter.solutions += 1
            return
        for col in range(n):
            board.append(col) # CHOOSE
            backtrack(row + 1) # EXPLORE
            board.pop() # UNCHOOSE
    backtrack(0)
    counter.report()
    return result

#Phần C: N-Queens với pruning
def solve_n_queens_with_pruning(n, counter):
    counter = Counter()
    result = []
    board = []
    def backtrack(row):
        counter.total_calls += 1
        if row == n:
            # PRUNING: Kiểm tra is_safe TRƯỚC khi đệ quy
            result.append(board.copy())
            counter.solutions += 1
            return
        for col in range(n):
            if is_safe(board, row, col, n):
                board.append(col) # CHOOSE
                backtrack(row + 1) # EXPLORE
                board.pop() # UNCHOOSE
    backtrack(0)
    counter.report()
    return result

#Phần D: So sánh hiệu suất
import time
def compare_n_queens(n):
    print(f"\n{'='*50}")
    print(f"So sánh N-Queens với N={n}")
    print(f"{'='*50}")
    # Không pruning
    print("\n[1] KHÔNG có pruning:")
    
    start = time.time()
    result1 = solve_n_queens_no_pruning(n, Counter())
    time1 = time.time() - start
    print(f"Thời gian: {time1:.6f} giây")
    # Có pruning
    print("\n[2] CÓ pruning:")
    start = time.time()
    result2 = solve_n_queens_with_pruning(n, Counter())
    time2 = time.time() - start
    print(f"Thời gian: {time2:.6f} giây")
    # So sánh
    print(f"\nTốc độ tăng: {time1/time2:.2f}x")
    # In giải pháp 
    if len(result2) > 0:
        print(f"\nMột giải pháp cho {n}-Queens:")
        print_board(result2[0], n)

#Test
compare_n_queens(4)
compare_n_queens(6)

#Bài 3: Subset Sum với pruning nâng cao
#Phần A: Subset Sum cơ bản
def subset_sum_basic(nums, target):
#Subset Sum cơ bản - KHÔNG có pruning
    counter = Subset_Counter()
    result = []
    def backtrack(start, path, current_sum):
        counter.calls += 1
        #todo: Base case - nếu current_sum == target
        if current_sum == target:
            result.append(path.copy())
            return
        #todo: Thử thêm các số từ vị trí start

        for i in range(start, len(nums)):
            # CHOOSE
            path.append(nums[i])            
            # EXPLORE
            backtrack(i + 1, path, current_sum + nums[i])
            # UNCHOOSE
            path.pop()
    backtrack(0, [], 0)
    return result, counter

#Phần B: Subset Sum với pruning
def subset_sum_pruning(nums, target):
    counter = Subset_Counter()
    nums.sort() # Sắp xếp để dễ dàng áp dụng pruning
    result = []
    def backtrack(start, path, current_sum):
        counter.calls += 1
        # Base case - nếu current_sum == target
        if current_sum == target:
            result.append(path.copy())
            return
        #1, Early termination
        if current_sum > target:
            counter.pruned += 1
            return
        for i in range(start, len(nums)):   
            #2, Sort + break
            if current_sum + nums[i] > target:
                counter.pruned += 1
                break #Các số sau còn lớn hơn nữa, không cần thử
            #3, Skip duplicates
            if i > start and nums[i] == nums[i-1]:
                continue #Bỏ qua số trùng lặp để tránh nghiệm trùng lặp
            #4, Remaining check:
            remaining_sum = sum(nums[i:]) #Tổng các số còn lại
            if current_sum + remaining_sum < target:
                break #Dù chọn tất cả số còn lại cũng không đủ, dừng thử
            # CHOOSE
            path.append(nums[i])
            # EXPLORE
            backtrack(i + 1, path, current_sum + nums[i])
            # UNCHOOSE
            path.pop()
    backtrack(0, [], 0)
    return result, counter

#Phần C: So sánh và đo lường
class Subset_Counter:
    def __init__(self):
        self.calls = 0
        self.pruned = 0

def compare_subset_sum(nums, target):

    print("=" * 60)
    print(f"Input size = {len(nums)}")
    print(f"Target = {target}")
    print("=" * 60)

    # Basic
    start = time.perf_counter()
    result_basic, counter_basic = subset_sum_basic(nums, target)
    time_basic = time.perf_counter() - start

    # Pruning
    start = time.perf_counter()
    result_pruning, counter_pruning = subset_sum_pruning(nums, target)
    time_pruning = time.perf_counter() - start

    print("\n[1] SUBSET SUM CƠ BẢN")
    print(f"Số nghiệm: {len(result_basic)}")
    print(f"Tổng số lần gọi hàm: {counter_basic.calls}")
    print(f"Thời gian chạy: {time_basic:.6f} giây")

    print("\n[2] SUBSET SUM CÓ PRUNING")
    print(f"Số nghiệm: {len(result_pruning)}")
    print(f"Tổng số lần gọi hàm: {counter_pruning.calls}")
    print(f"Số nhánh đã cắt tỉa: {counter_pruning.pruned}")

    if counter_pruning.calls > 0:
        rate = counter_pruning.pruned / (
            counter_pruning.calls + counter_pruning.pruned
        ) * 100
        print(f"Tỷ lệ cắt: {rate:.2f}%")

    print(f"Thời gian chạy: {time_pruning:.6f} giây")

    if time_pruning > 0:
        print(f"Tốc độ tăng: {time_basic / time_pruning:.2f} lần")


# Test theo yêu cầu đề bài
nums = list(range(1, 20))
target = 50

compare_subset_sum(nums, target)