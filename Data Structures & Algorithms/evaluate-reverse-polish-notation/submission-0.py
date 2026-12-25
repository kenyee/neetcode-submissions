class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        num_stack = []

        for token in tokens:
            match token:
                case '+':
                    num_stack.append(num_stack.pop() + num_stack.pop())
                case '-':
                    second = num_stack.pop()
                    first = num_stack.pop()
                    num_stack.append(first - second)
                case '*':
                    num_stack.append(num_stack.pop() * num_stack.pop())
                case '/':
                    second = num_stack.pop()
                    first = num_stack.pop()
                    num_stack.append(int(first / second))
                case _:
                    num_stack.append(int(token))
        
        return num_stack.pop()
        