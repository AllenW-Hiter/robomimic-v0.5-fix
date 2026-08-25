from robomimic.algo.algo import (
    register_algo_factory_func,
    algo_name_to_factory_func,
    algo_factory,
    Algo,
    PolicyAlgo,
    ValueAlgo,
    PlannerAlgo,
    HierarchicalAlgo,
    RolloutPolicy,
)


def register_default_algos(*args, **kwargs):
    """
    Disabled in the LRB fork.

    LRB uses this fork only as a lightweight environment adapter for the robosuite
    benchmark tasks. Importing every training algorithm by default pulls optional
    packages such as diffusers and model visualization dependencies into simple
    environment creation code, so the training algorithm registry is intentionally
    not populated.
    """
    raise RuntimeError(
        "robomimic training algorithms are disabled in the LRB fork. "
        "Use upstream robomimic or restore the optional training dependencies "
        "if checkpoint training / policy loading is required."
    )
