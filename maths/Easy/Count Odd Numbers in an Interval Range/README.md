# Count Odd Numbers in an Interval Range

| Field | Value |
|-------|-------|
| **Platform** | LeetCode |
| **Difficulty** | Easy |
| **Language** | python |
| **Solved On** | December 29, 2026 |
| **Link** | [View Problem](https://leetcode.com/problems/count-odd-numbers-in-an-interval-range/) |
| **Runtime** | 16 ms |
| **Memory** | 12.3 MB |

## Problem Description

<p>Given two non-negative integers <code>low</code> and <code><font face="monospace">high</font></code>. Return the <em>count of odd numbers between </em><code>low</code><em> and </em><code><font face="monospace">high</font></code><em>&nbsp;(inclusive)</em>.</p>

<p>&nbsp;</p>
<p><span class="float-right -my-0.5 ml-2 inline-flex select-none items-center" data-example-lang-controls=""><span role="group" class="inline-flex h-6 items-center rounded-sd-md bg-sd-muted p-0.5" data-example-lang-toggle=""><button type="button" aria-pressed="true" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-sd-border bg-sd-background text-sd-foreground">Original</button><button type="button" aria-pressed="false" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-transparent text-sd-muted-foreground hover:text-sd-foreground">Python</button></span></span><strong class="example">Example 1:</strong></p>

<pre><strong>Input:</strong> low = 3, high = 7
<strong>Output:</strong> 3
<b>Explanation: </b>The odd numbers between 3 and 7 are [3,5,7].</pre>

<p><strong class="example">Example 2:</strong></p>

<pre><strong>Input:</strong> low = 8, high = 10
<strong>Output:</strong> 1
<b>Explanation: </b>The odd numbers between 8 and 10 are [9].</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>0 &lt;= low &lt;= high&nbsp;&lt;= 10^9</code></li>
</ul>

##  Top Community Optimal Approach

<details>
<summary>Click to expand</summary>

**Title**: 🔥O(1)-TC | 🚀Super Easy Solution🚀||🔥C++🔥|| Python3 || Java || Commented
**Author**: [@Naman_Ag](https://leetcode.com/Naman_Ag/)
**Upvotes**: 94 👍
**Link**: [View Original Post](https://leetcode.com/problems/count-odd-numbers-in-an-interval-range/solutions/3178012/)

---

# Consider\uD83D\uDC4D
```
                    Please Upvote If You Find It Helpful
```
# Intuition
Intuition is very simple, as we know that the in any range the number of odd and even numbers are equal.
So, we calculate the how many numbers in the range and divide them by `2`.
And if `low` or `high` is **odd** then we have an additional `odd` number and then we return the answer.
<!-- Describe your first thoughts on how to solve this problem. -->

# Approach
    Example
    low = 4, high = 10 
    Odd numbers - (5,7,9) -> (10-4)/2 = 3

    low = 4, high = 11 
    Odd numbers - (5,7,9,11) -> (11-4)/2 = 3, as high is odd, 3+1 = 4
<!-- Describe your approach to solving the problem. -->

# Complexity
- Time complexity: O(1)
<!-- Add your time complexity here, e.g. $$O(n)$$ -->

- Space complexity: O(1)
<!-- Add your space complexity here, e.g. $$O(n)$$ -->
# Consider\uD83D\uDC4D
    Thanks for upvoting\uD83D\uDE0A. 
# Code
```C++ []
class Solution {
public:
    int countOdds(int low, int high) {
        // Initialize odd with the number of even numbers between low and high.
        int odd = (high - low)/2;

        // If either low or high is odd, increment odd by 1.
        if(low % 2 || high % 2)
            odd++;

        // Return the number of odd numbers between low and high.
        return odd;
    }
};

```
```python []
class Solution:
    def countOdds(self, low: int, high: int) -> int:
        # Initialize odd with the number of even numbers between low and high.
        odd = (high - low) // 2
        
        # If either low or high is odd, increment odd by 1.
        if low % 2 == 1 or high % 2 == 1:
            odd += 1
        
        # Return the number of odd numbers between low and high.
        return odd

```
```Javs []
class Solution {
    public int countOdds(int low, int high) {
        // Initialize odd with the number of even numbers between low and high.
        int odd = (high - low) / 2;
        
        // If either low or high is odd, increment odd by 1.
        if (low % 2 == 1 || high % 2 == 1) {
            odd++;
        }
        
        // Return the number of odd numbers between low and high.
        return odd;
    }
}

```
```
                        Give a \uD83D\uDC4D. It motivates me alot
```
Let\'s Connect On [Linkedin](https://www.linkedin.com/in/naman-agarwal-0551aa1aa/)


</details>
