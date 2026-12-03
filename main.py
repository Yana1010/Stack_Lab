
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_valid_parentheses(s):
    stack = []
    pairs = {
        ')': '(',
        ']': '[',
        '}': '{'
    }

    for char in s:
        if char in '([{':
            stack.append(char)
        else:
            if not stack or stack.pop() != pairs[char]:
                return False

    return len(stack) == 0


def inorder_traversal(root):
    result = []
    stack = []
    current = root

    while current or stack:
        while current:
            stack.append(current)
            current = current.left

        current = stack.pop()
        result.append(current.val)
        current = current.right

    return result


class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val):
        self.stack.append(val)

        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)

    def pop(self):
        val = self.stack.pop()

        if val == self.min_stack[-1]:
            self.min_stack.pop()

    def top(self):
        return self.stack[-1]

    def getMin(self):
        return self.min_stack[-1]


class MyQueue:
    def __init__(self):
        self.input_stack = []
        self.output_stack = []

    def push(self, x):
        self.input_stack.append(x)

    def transfer(self):
        if not self.output_stack:
            while self.input_stack:
                self.output_stack.append(self.input_stack.pop())

    def pop(self):
        self.transfer()
        return self.output_stack.pop()

    def peek(self):
        self.transfer()
        return self.output_stack[-1]

    def empty(self):
        return not self.input_stack and not self.output_stack


def decode_string(s):
    stack = []
    current_string = ""
    current_number = 0

    for char in s:
        if char.isdigit():
            current_number = current_number * 10 + int(char)

        elif char == '[':
            stack.append((current_string, current_number))
            current_string = ""
            current_number = 0

        elif char == ']':
            previous_string, number = stack.pop()
            current_string = previous_string + current_string * number

        else:
            current_string += char

    return current_string


def eval_rpn(tokens):
    stack = []

    for token in tokens:
        if token not in ['+', '-', '*', '/']:
            stack.append(int(token))
        else:
            b = stack.pop()
            a = stack.pop()

            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            elif token == '/':
                result = abs(a) // abs(b)

                if (a < 0) != (b < 0):
                    result = -result

                stack.append(result)

    return stack[-1]


def longest_valid_parentheses(s):
    stack = [-1]
    maximum = 0

    for i in range(len(s)):
        if s[i] == '(':
            stack.append(i)
        else:
            stack.pop()

            if not stack:
                stack.append(i)
            else:
                maximum = max(maximum, i - stack[-1])

    return maximum


def main():
    print("ЛАБОРАТОРНА РОБОТА: СТЕК")
    print()

    print("1. Валідні дужки:")
    print(is_valid_parentheses("()[]{}"))
    print(is_valid_parentheses("(]"))

    print("\n2. Обхід бінарного дерева (Inorder):")
    root = TreeNode(1)
    root.right = TreeNode(2)
    root.right.left = TreeNode(3)
    print(inorder_traversal(root))

    print("\n3. Мінімальний стек:")
    min_stack = MinStack()
    min_stack.push(-2)
    min_stack.push(0)
    min_stack.push(-3)
    print("Мінімум:", min_stack.getMin())
    min_stack.pop()
    print("Верхній елемент:", min_stack.top())
    print("Мінімум:", min_stack.getMin())

    print("\n4. Черга з використанням двох стеків:")
    queue = MyQueue()
    queue.push(1)
    queue.push(2)
    print("Перший елемент:", queue.peek())
    print("Видалений елемент:", queue.pop())
    print("Черга порожня:", queue.empty())

    print("\n5. Декодування рядка:")
    print(decode_string("3[a2[c]]"))

    print("\n6. Зворотна польська нотація:")
    print(eval_rpn(["2", "1", "+", "3", "*"]))
    print(eval_rpn(["4", "13", "5", "/", "+"]))

    print("\n7. Найдовші дійсні дужки:")
    print(longest_valid_parentheses(")()())"))


if __name__ == "__main__":
    main()
