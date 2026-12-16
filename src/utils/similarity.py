from typing import Any, Iterable, Mapping
from src.operations.git.diff.logic.per_type import old_new_diff


def adjust_multiple_scores(scores: list[tuple[float,float]]):
	total_weight = 0
	for score in scores:
		total_weight += score[1]
	final_score = 0
	for score in scores:
		current_weight = score[1]
		final_score += score[0] * (current_weight/total_weight)
	return final_score


def property_diff_score(
	keys: Iterable[str],
    source: Mapping[str, Any],
    new: Mapping[str, Any] | None,
    exculsion: list[str] = []
):
	count = 0
	for key in keys:
		count += 1
	diff = old_new_diff(keys,source,new,exclusion=exculsion) or []
	changes = len(diff)
	return ((count - changes)/count) * 100
