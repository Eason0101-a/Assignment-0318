"""
Assignment 1: Stack 和 Queue - 簡潔實現
包含核心操作和時間複雜度分析
"""

from collections import deque


class Stack:
    """堆棧 - LIFO (後進先出)"""
    
    def __init__(self):
        """初始化 - O(1)"""
        self.items = []
    
    def push(self, item):
        """推入元素 - O(1)"""
        self.items.append(item)
    
    def pop(self):
        """彈出元素 - O(1)"""
        if not self.is_empty():
            return self.items.pop()
        return None
    
    def peek(self):
        """查看頂部 - O(1)"""
        if not self.is_empty():
            return self.items[-1]
        return None
    
    def is_empty(self):
        """檢查是否為空 - O(1)"""
        return len(self.items) == 0
    
    def size(self):
        """獲取大小 - O(1)"""
        return len(self.items)
    
    def __str__(self):
        return f"Stack{self.items}"


class Queue:
    """隊列 - FIFO (先進先出)"""
    
    def __init__(self):
        """初始化 - O(1)"""
        self.items = deque()
    
    def enqueue(self, item):
        """加入隊列 - O(1)"""
        self.items.append(item)
    
    def dequeue(self):
        """移除隊列 - O(1)"""
        if not self.is_empty():
            return self.items.popleft()
        return None
    
    def peek(self):
        """查看隊頭 - O(1)"""
        if not self.is_empty():
            return self.items[0]
        return None
    
    def is_empty(self):
        """檢查是否為空 - O(1)"""
        return len(self.items) == 0
    
    def size(self):
        """獲取大小 - O(1)"""
        return len(self.items)
    
    def __str__(self):
        return f"Queue{list(self.items)}"


# ============================================================================
# 時間複雜度分析
# ============================================================================

TIME_COMPLEXITY_ANALYSIS = """
╔═══════════════════════════════════════════════════════════════════════╗
║              Stack 和 Queue 時間複雜度分析                            ║
╚═══════════════════════════════════════════════════════════════════════╝

【Stack 時間複雜度】
┌──────────────┬──────────┬──────────────────────────────────────┐
│   操作       │  複雜度  │         解釋                         │
├──────────────┼──────────┼──────────────────────────────────────┤
│ push(item)   │  O(1)    │ list.append() 末尾追加，常數時間     │
│ pop()        │  O(1)    │ list.pop() 末尾移除，無需移動元素   │
│ peek()       │  O(1)    │ 存取最後元素 items[-1]              │
│ is_empty()   │  O(1)    │ 檢查長度 len() == 0                 │
│ size()       │  O(1)    │ 獲取列表大小 len()                  │
└──────────────┴──────────┴──────────────────────────────────────┘

結論: Stack 所有操作都是 O(1) ✓


【Queue 時間複雜度】
使用 collections.deque 實現（推薦）
┌──────────────┬──────────┬──────────────────────────────────────┐
│   操作       │  複雜度  │         解釋                         │
├──────────────┼──────────┼──────────────────────────────────────┤
│ enqueue()    │  O(1)    │ deque.append() 末尾追加              │
│ dequeue()    │  O(1)    │ deque.popleft() 首端移除，常數時間  │
│ peek()       │  O(1)    │ 存取首元素 items[0]                 │
│ is_empty()   │  O(1)    │ 檢查長度                            │
│ size()       │  O(1)    │ 獲取大小                            │
└──────────────┴──────────┴──────────────────────────────────────┘

結論: Queue 所有操作都是 O(1) ✓

⚠️  警告: 不要用 list.pop(0) 實現 Queue，會導致 O(n) 複雜度！


【為什麼使用 deque?】
─────────────────────────────────────────────────────────────────────
list 實現: pop(0) 時需要移動所有元素
  [1][2][3][4][5] → 移除 1 → [2][3][4][5]
  需要移動: 2→1, 3→2, 4→3, 5→4 (4次) = O(n)

deque 實現: popleft() 只更新首指針
  front →[1][2][3][4][5]← rear
  移除時只需: front++ = O(1)


【應用場景】
─────────────────────────────────────────────────────────────────────
Stack:
  • 括號匹配驗證
  • 表達式求值
  • 函數調用棧
  • 撤銷 (Undo) 功能
  • 深度優先搜索 (DFS)

Queue:
  • 任務隊列
  • 打印隊列
  • 廣度優先搜索 (BFS)
  • 訊息隊列
  • 緩衝區管理
"""


# ============================================================================
# 簡單測試
# ============================================================================

def test_stack():
    """Stack 基本測試"""
    print("\n【Stack 測試】")
    print("-" * 50)
    
    s = Stack()
    print(f"新Stack: {s}, 是否為空: {s.is_empty()}")
    
    # 推入
    for val in [10, 20, 30]:
        s.push(val)
    print(f"推入 [10, 20, 30]: {s}")
    print(f"大小: {s.size()}")
    
    # 查看頂部
    print(f"頂部 (peek): {s.peek()}")
    
    # 彈出
    print(f"彈出: {s.pop()}, 剩餘: {s}")
    print(f"彈出: {s.pop()}, 剩餘: {s}")
    
    print(f"是否為空: {s.is_empty()}")


def test_queue():
    """Queue 基本測試"""
    print("\n【Queue 測試】")
    print("-" * 50)
    
    q = Queue()
    print(f"新Queue: {q}, 是否為空: {q.is_empty()}")
    
    # 加入
    for val in [100, 200, 300]:
        q.enqueue(val)
    print(f"加入 [100, 200, 300]: {q}")
    print(f"大小: {q.size()}")
    
    # 查看隊頭
    print(f"隊頭 (peek): {q.peek()}")
    
    # 移除
    print(f"移除: {q.dequeue()}, 剩餘: {q}")
    print(f"移除: {q.dequeue()}, 剩餘: {q}")
    
    print(f"是否為空: {q.is_empty()}")


def test_applications():
    """實際應用測試"""
    print("\n【實際應用】")
    print("-" * 50)
    
    # 應用1: 括號匹配
    print("\n1. 括號匹配驗證 (使用 Stack)")
    
    def match_parentheses(expr):
        stack = Stack()
        pairs = {'(': ')', '[': ']', '{': '}'}
        
        for char in expr:
            if char in pairs:
                stack.push(char)
            elif char in pairs.values():
                if stack.is_empty() or pairs[stack.pop()] != char:
                    return False
        
        return stack.is_empty()
    
    tests = ["(())", "([{}])", "(]", "((()))"]
    for expr in tests:
        result = match_parentheses(expr)
        status = "✓" if result else "✗"
        print(f"  {status} {expr} → {result}")
    
    # 應用2: 字符串反轉
    print("\n2. 字符串反轉 (使用 Stack)")
    
    def reverse_string(s):
        stack = Stack()
        for char in s:
            stack.push(char)
        
        result = ""
        while not stack.is_empty():
            result += stack.pop()
        return result
    
    for word in ["hello", "Stack2026"]:
        reversed_word = reverse_string(word)
        print(f"  '{word}' → '{reversed_word}'")
    
    # 應用3: BFS (廣度優先搜索)
    print("\n3. BFS - 廣度優先搜索 (使用 Queue)")
    
    def bfs(start, graph):
        visited = set()
        queue = Queue()
        queue.enqueue(start)
        visited.add(start)
        result = []
        
        while not queue.is_empty():
            node = queue.dequeue()
            result.append(node)
            
            for neighbor in graph.get(node, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.enqueue(neighbor)
        
        return result
    
    graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D'],
        'C': ['A', 'E'],
        'D': ['B'],
        'E': ['C', 'F'],
        'F': ['E']
    }
    
    bfs_result = bfs('A', graph)
    print(f"  BFS遍歷: {' → '.join(bfs_result)}")


def interactive_mode():
    """交互式模式 - 用戶可以自己輸入數字"""
    print("\n" + "=" * 70)
    print("🎮 交互式模式 - 自己操作 Stack 和 Queue")
    print("=" * 70)
    
    stack = Stack()
    queue = Queue()
    
    while True:
        print("\n【主菜單】")
        print("1. Stack 操作")
        print("2. Queue 操作")
        print("3. 查看時間複雜度分析")
        print("4. 退出")
        
        choice = input("\n請選擇 (1-4): ").strip()
        
        if choice == "1":
            stack_menu(stack)
        elif choice == "2":
            queue_menu(queue)
        elif choice == "3":
            print(TIME_COMPLEXITY_ANALYSIS)
        elif choice == "4":
            print("\n👋 再見！")
            break
        else:
            print("❌ 無效選擇，請重試")


def stack_menu(stack):
    """Stack 操作菜單"""
    while True:
        print("\n【Stack 操作】")
        print(f"當前: {stack}")
        print(f"大小: {stack.size()}, 是否為空: {stack.is_empty()}")
        print("\n1. 推入 (push)")
        print("2. 彈出 (pop)")
        print("3. 查看頂部 (peek)")
        print("4. 清空")
        print("5. 返回主菜單")
        
        choice = input("\n請選擇 (1-5): ").strip()
        
        if choice == "1":
            try:
                num = int(input("輸入數字: "))
                stack.push(num)
                print(f"✓ 推入 {num}, 現在: {stack}")
            except ValueError:
                print("❌ 請輸入有效的數字")
        
        elif choice == "2":
            val = stack.pop()
            if val is not None:
                print(f"✓ 彈出 {val}, 現在: {stack}")
            else:
                print("❌ Stack 為空，無法彈出")
        
        elif choice == "3":
            val = stack.peek()
            if val is not None:
                print(f"✓ 頂部元素: {val}")
            else:
                print("❌ Stack 為空")
        
        elif choice == "4":
            stack.items.clear()
            print("✓ Stack 已清空")
        
        elif choice == "5":
            break
        
        else:
            print("❌ 無效選擇，請重試")


def queue_menu(queue):
    """Queue 操作菜單"""
    while True:
        print("\n【Queue 操作】")
        print(f"當前: {queue}")
        print(f"大小: {queue.size()}, 是否為空: {queue.is_empty()}")
        print("\n1. 加入 (enqueue)")
        print("2. 移除 (dequeue)")
        print("3. 查看隊頭 (peek)")
        print("4. 清空")
        print("5. 返回主菜單")
        
        choice = input("\n請選擇 (1-5): ").strip()
        
        if choice == "1":
            try:
                num = int(input("輸入數字: "))
                queue.enqueue(num)
                print(f"✓ 加入 {num}, 現在: {queue}")
            except ValueError:
                print("❌ 請輸入有效的數字")
        
        elif choice == "2":
            val = queue.dequeue()
            if val is not None:
                print(f"✓ 移除 {val}, 現在: {queue}")
            else:
                print("❌ Queue 為空，無法移除")
        
        elif choice == "3":
            val = queue.peek()
            if val is not None:
                print(f"✓ 隊頭元素: {val}")
            else:
                print("❌ Queue 為空")
        
        elif choice == "4":
            queue.items.clear()
            print("✓ Queue 已清空")
        
        elif choice == "5":
            break
        
        else:
            print("❌ 無效選擇，請重試")


def main():
    """主程序"""
    print("\n" + "=" * 70)
    print("Assignment 1: Stack 和 Queue - 簡潔實現")
    print("=" * 70)
    
    while True:
        print("\n【啟動菜單】")
        print("1. 自動演示 (查看範例)")
        print("2. 交互式模式 (自己操作)")
        print("3. 退出")
        
        choice = input("\n請選擇 (1-3): ").strip()
        
        if choice == "1":
            # 自動演示
            print(TIME_COMPLEXITY_ANALYSIS)
            test_stack()
            test_queue()
            test_applications()
        
        elif choice == "2":
            # 交互式模式
            interactive_mode()
        
        elif choice == "3":
            print("\n👋 感謝使用！")
            break
        
        else:
            print("❌ 無效選擇，請重試")


if __name__ == "__main__":
    main()
