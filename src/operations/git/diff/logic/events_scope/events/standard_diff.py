from src.operations.git.diff.logic.events_scope.events.shared import general_event_similarity_score
from src.operations.git.diff.logic.events_scope.events.instructions import diff_instructions
from src.operations.git.diff.types import StandardEventDiff
from src.operations.project.types import StandardEventData
from src.utils.diff import basic_event_properties_diff, context_aware_variable_diff

def standard_event_similarity_score(evtA: StandardEventData, evtB: StandardEventData):
	return general_event_similarity_score(evtA,evtB)

def standard_diff(evtA: StandardEventData, evtB: StandardEventData):
	actions = diff_instructions(evtA["actions"],evtB["actions"])
	conditions = diff_instructions(evtA["conditions"],evtB["conditions"])
	variables = context_aware_variable_diff(evtA.get("variables"),evtB.get("variables"))
	properties = basic_event_properties_diff(evtA,evtB)

	return StandardEventDiff(
		actions=actions,
		conditions=conditions,
		type="Standard Event",
		variables=variables,
		properties=properties
	)
