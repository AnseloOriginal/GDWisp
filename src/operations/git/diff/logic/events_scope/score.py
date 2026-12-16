from src.operations.git.diff.logic.events_scope.events.foreach import foreach_event_similarity_score
from src.operations.git.diff.logic.events_scope.events.foreach_child_variable import foreach_child_variable_event_similarity_score
from src.operations.git.diff.logic.events_scope.events.link import link_similarity_score
from src.operations.git.diff.logic.events_scope.events.repeat import repeat_event_similarity_score
from src.operations.git.diff.logic.events_scope.events.while_event import while_event_similarity_score
from src.operations.git.diff.logic.events_scope.events.standard_diff import standard_event_similarity_score
from src.operations.git.diff.logic.events_scope.events.comment import comment_similarity_score
from src.operations.project.types import EventData
import src.utils.typing as check


def similarity_score(
	evt_a: EventData, 
	evt_b: EventData,
	evt_a_location: float,
	evt_b_location: float
):
	if evt_b["type"] != evt_a["type"]:
		return 0

	if evt_a_location == 0:
		evt_a_location = 0.00001

	if evt_b_location == 0:
		evt_b_location = 0.00001

	location_score = location_similarity_score(evt_a_location,evt_b_location)
	score = 0
	if check.is_comment(evt_a) and check.is_comment(evt_b):
		score = comment_similarity_score(evt_a,evt_b)
	elif check.is_standard_event(evt_a) and check.is_standard_event(evt_b):
		score = standard_event_similarity_score(evt_a,evt_b)
	elif check.is_while_event(evt_a) and check.is_while_event(evt_b):
		score = while_event_similarity_score(evt_a,evt_b)
	elif check.is_repeat_event(evt_a) and check.is_repeat_event(evt_b):
		score = repeat_event_similarity_score(evt_a,evt_b)
	elif check.is_for_each_event(evt_a) and check.is_for_each_event(evt_b):
		score = foreach_event_similarity_score(evt_a,evt_b)
	elif check.is_for_each_child_event(evt_a) and check.is_for_each_child_event(evt_b):
		score = foreach_child_variable_event_similarity_score(evt_a,evt_b)
	elif check.is_link_event(evt_a) and check.is_link_event(evt_b):
		score = link_similarity_score(evt_a,evt_b)

	return (location_score + score) / 2

def location_similarity_score(x: float, y: float):
	if x == y:
		return 100

	if x == 0:
		x = 0.00001

	if y == 0:
		y = 0.00001

	
	''' 
	Original formula ((100 - (abs(x-y)/x)*100) + (100 - (abs(x-y)/y)*100))/2
	Get the diff of A and B then their mean
	'''
	return round(max(100 - (50*abs(x-y)*(1/x+1/y)), 0))
