class Solution:
    def isValid(self, s: str) -> bool:
        my_stack = []
        for i, a in enumerate(s):
            if a == '[' or a == '{' or a == '(':
                my_stack.append(a)
            else:
                if len(my_stack) == 0:
                    return False
                top = my_stack.pop()
                if a == ']' and top != '[':
                    return False
                if a == '}' and top != '{':
                    return False
                if a == ')' and top != '(':
                    return False
        if len(my_stack) > 0:
            return False
        return True
                     