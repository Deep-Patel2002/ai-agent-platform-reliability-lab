def can_evict(current_available: int, min_available: int) -> bool:
    return current_available - 1 >= min_available
