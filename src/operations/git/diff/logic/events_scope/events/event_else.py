from src.operations.git.diff.logic.events_scope.events.shared import general_event_similarity_score
from src.operations.git.diff.logic.per_type import old_new_diff
from src.operations.git.diff.logic.events_scope.events.instructions import diff_instructions
from src.operations.git.diff.types import ElseEventDiff
from src.operations.project.types import ElseEventData
from src.utils.diff import basic_event_properties_diff, context_aware_variable_diff

def else_event_similarity_score(evtA: ElseEventData, evtB: ElseEventData):
	return general_event_similarity_score(evtA,evtB)

def else_event_diff(evtA: ElseEventData, evtB: ElseEventData):
	actions = diff_instructions(evtA["actions"],evtB["actions"])
	conditions = diff_instructions(evtA["conditions"],evtB["conditions"])
	variables = context_aware_variable_diff(evtA.get("variables"),evtB.get("variables"))
	properties = basic_event_properties_diff(evtA,evtB)

	return ElseEventDiff(
		actions=actions,
		conditions=conditions,
		type="Else Event",
		variables=variables,
		properties=properties
	)
