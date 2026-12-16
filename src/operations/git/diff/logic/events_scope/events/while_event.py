from src.operations.git.diff.logic.per_type import old_new_diff
from src.operations.git.diff.logic.events_scope.events.shared import general_event_similarity_score
from src.operations.git.diff.logic.events_scope.events.instructions import diff_instructions
from src.operations.git.diff.types import StandardEventDiff, WhileEventDiff
from src.operations.project.types import StandardEventData, WhileEventData
from src.utils.diff import basic_event_properties_diff, context_aware_variable_diff
from src.utils.similarity import adjust_multiple_scores, property_diff_score

special_keys = ["loopIndexVariable","infiniteLoopWarning"]
def while_event_similarity_score(evtA: WhileEventData, evtB: WhileEventData):
	return adjust_multiple_scores([
		(general_event_similarity_score(evtA,evtB),75),
		(property_diff_score(special_keys,evtA,evtB),25)
	])

def while_event_properties_diff(evtA: WhileEventData, evtB: WhileEventData):
    return old_new_diff(
        special_keys,
        evtA, evtB,
        alt_names={
        	"loopIndexVariable": "Loop Index Variable", 
        	"infiniteLoopWarning": "Infinite Loop Warning"
        }
    )

def while_diff(evtA: WhileEventData, evtB: WhileEventData):
	actions = diff_instructions(evtA["actions"],evtB["actions"])
	conditions = diff_instructions(evtA["conditions"],evtB["conditions"])
	variables = context_aware_variable_diff(evtA.get("variables"),evtB.get("variables"))
	properties = basic_event_properties_diff(evtA,evtB)
	while_conditions = diff_instructions(evtA["whileConditions"],evtB["whileConditions"])

	return WhileEventDiff(
		actions=actions,
		conditions=conditions,
		type="While Event",
		variables=variables,
		properties=properties,
		while_conditions=while_conditions,
		special_properties=None
	)
