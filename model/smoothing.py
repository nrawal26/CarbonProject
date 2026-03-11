previous_ci = None

def smooth_ci(current_ci, alpha=0.3):

    global previous_ci

    if previous_ci is None:
        previous_ci = current_ci
        return current_ci

    smoothed = alpha * current_ci + (1-alpha) * previous_ci

    previous_ci = smoothed

    return smoothed