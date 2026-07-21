def longestValidParentheses(s):
    stk = [-1]  
    count = 0
    for i in range(len(s)):  
        if s[i] == '(':   
            stk.append(i)
        else:
            stk.pop() 
            if not stk:
                stk.append(i)
            else:
                count = max(count , i-stk[-1]) 
    return count

# here i use a simple stack to keep track of the indices of the parentheses
# when we encounter a '(', we push its index onto the stac 
# When we encounter a ')' we pop the top index from the stack If the stack becomes empty after popping
# it means we have found a valid substring, and we update the count accordingly
# If the stack is not empty we calculate the length of the current valid substring by subtracting the index of the last unmatched '(' from the current index
# finally we return the maximum length found
