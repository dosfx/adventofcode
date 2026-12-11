from collections import deque
import functools
from math import ceil, sqrt


with open("input.txt") as f:
    seed = f.readline().split(":")[1].strip()
    start = int(f.readline().split(":")[1].strip()) - 1  # they number 1 based
    length = int(f.readline().split(":")[1].strip())
start += 100000000000000


def index2step(index: int) -> int:
    if index < len(seed):
        return 0
    index -= len(seed)
    return ceil((sqrt(1 + (8 * (index + 1))) - 1) / 2)


def step2index(step: int) -> int:
    if step == 0:
        return 0
    return ((step * (step - 1)) // 2) + len(seed)


@functools.cache
def get_step_str(step: int) -> str:
    if step == 0:
        return seed
    start_index = step - 1
    end_index = step + step - 2
    start_step = index2step(start_index)
    end_step = index2step(end_index)
    ret = deque("")
    if start_step == end_step:
        step_str = get_step_str(start_step)
        index = step2index(start_step)
        for i in range(start_index - index, end_index - index + 1):
            ret.appendleft(step_str[i])
    else:
        step_str = get_step_str(start_step)
        index = step2index(start_step)
        for i in range(start_index - index, len(step_str)):
            ret.appendleft(step_str[i])
        index += len(step_str)
        for mid_step in range(start_step + 1, end_step):
            step_str = get_step_str(mid_step)
            for c in step_str:
                ret.appendleft(c)
            index += len(step_str)
        step_str = get_step_str(end_step)
        for i in range(0, end_index - index + 1):
            ret.appendleft(step_str[i])
    return "".join(ret)


generate = list("")
for i in range(start, start + length):
    step = index2step(i)
    step_str = get_step_str(step)
    step_index = step2index(step)
    generate.append(step_str[i - step_index])
print("".join(generate))
