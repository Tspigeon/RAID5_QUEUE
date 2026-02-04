import pandas as pd
import numpy as np
from scipy.optimize import minimize, Bounds, NonlinearConstraint
import json
import warnings

warnings.filterwarnings('ignore')


TH = 0.001
TM = 0.7

def write_result_to_json(d_values, queue_lengths, output_path="result.json"):
    result = {}

    for i in range(4):
        result[f"SSD{i+1}"] = {
            "cache_size": float(d_values[i]),
            "queue_length": float(queue_lengths[i])
        }

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=4)

    print(f"\n结果已写入 JSON 文件：{output_path}")

def calculate_queue_length(d, th, tm, k, c, lambda_rate):
    """仍然保留，用于调整后队列长度计算"""
    if d <= 0:
        return float('inf')

    hit_rate = 1.0 - np.exp(k * d ** c)
    avg_response_time = hit_rate * th + (1 - hit_rate) * tm
    mu_rate = 1.0 / avg_response_time
    ro = lambda_rate / mu_rate

    if ro >= 1 or ro <= 0:
        return 1e9

    return ro + (ro*ro / (2*(1-ro)))


# =========================
# 新增：从 CSV 读取初始队列长度
# =========================
def read_ssd_data_from_csv(csv_path):
    """
    CSV 每一行：
    queue_length, k, c, lambda
    """
    df = pd.read_csv(csv_path, header=None)

    initial_lengths = df.iloc[:, 0].values.tolist()

    d_init_values = df.iloc[:, 4].values.tolist()

    ssd_params = []
    for i in range(4):
        k = df.iloc[i, 1]
        c = df.iloc[i, 2]
        lambda_rate = df.iloc[i, 3]
        ssd_params.append((TH, TM, k, c, lambda_rate))

    return initial_lengths, ssd_params, d_init_values

def adjust_three_ssds(ssd_params, d_current, initial_lengths, max_consistency=0.01):

    current_lengths = initial_lengths.copy()

    sorted_idx = sorted(range(4), key=lambda i: current_lengths[i])
    shortest1, shortest2, longest = sorted_idx[0], sorted_idx[1], sorted_idx[-1]

    original_max_length = current_lengths[longest]

    def get_adjusted_d(x):
        d_new = d_current.copy()
        d_new[longest] += x
        d_new[shortest1] -= x
        d_new[shortest2] -= x
        return d_new

    def objective(x):
        d_new = get_adjusted_d(x)

        lengths = [
            calculate_queue_length(d_new[i], *ssd_params[i])
            for i in [longest, shortest2]
        ]

        if not all(np.isfinite(lengths)):
            return np.inf

        return (max(lengths) - min(lengths)) / np.mean(lengths)

    def max_length_constraint(x):
        d_new = get_adjusted_d(x)
        lengths = [
            calculate_queue_length(d_new[i], *ssd_params[i])
            for i in range(4)
        ]
        if not all(np.isfinite(lengths)):
            return -1.0
        return original_max_length - max(lengths) - 1e-6

    max_adjust = 0.2
    bounds = Bounds(
        [0.0],
        [min(max_adjust, d_current[shortest1], d_current[shortest2])]
    )

    constraints = [
        NonlinearConstraint(max_length_constraint, 0, np.inf),
        NonlinearConstraint(lambda x: np.min(get_adjusted_d(x)), 0, np.inf)
    ]

    res = minimize(
        objective,
        x0=[0.1],
        method='trust-constr',
        bounds=bounds,
        constraints=constraints,
        options={'maxiter': 300}
    )

    if not res.success:
        return None, None, False

    d_new = get_adjusted_d(res.x[0])

    new_lengths = [
        calculate_queue_length(d_new[i], *ssd_params[i])
        for i in range(4)
    ]

    return d_new, new_lengths, True



def iterative_optimization(ssd_params, initial_lengths, d_init, max_consistency=0.01, max_iterations=1):

    d_current = np.array(d_init, dtype=float)
    lengths = initial_lengths.copy()

    for _ in range(max_iterations):
        d_new, new_lengths, success = adjust_three_ssds(
            ssd_params, d_current, lengths, max_consistency
        )
        if not success:
            break

        d_current = d_new
        lengths = new_lengths

    return d_current, lengths



def main():
    csv_path = "./result/I.csv"

    initial_lengths, ssd_params, d_init = read_ssd_data_from_csv(csv_path)

    d_final, final_lengths = iterative_optimization(
        ssd_params,
        initial_lengths,
        d_init,
        max_consistency=0.01,
        max_iterations=1
    )

    d_final = d_final - d_init

    write_result_to_json(
        d_final,
        final_lengths,
        output_path="./result/I.json"
    )

if __name__ == "__main__":
    main()
