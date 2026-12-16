from src.operations.git.diff.logic.per_type import old_new_diff
from src.operations.git.diff.logic.events_scope.events.shared import general_event_similarity_score
from src.operations.git.diff.logic.events_scope.events.instructions import diff_instructions
from src.operations.git.diff.types import ForEachChildVariableEventDiff
from src.operations.project.types import ForEachChildVariableEventData
from src.utils.diff import basic_event_properties_diff, context_aware_variable_diff
from src.utils.similarity import adjust_multiple_scores, property_diff_score

special_keys = [
	"iterableVariableName","valueIteratorVariableName",
	"keyIteratorVariableName","loopIndexVariable"
]

def foreach_child_variable_event_similarity_score(
	evtA: ForEachChildVariableEventData, 
	evtB: ForEachChildVariableEventData
):
	return adjust_multiple_scores([
		(general_event_similarity_score(evtA,evtB),75),
		(property_diff_score(special_keys,evtA,evtB),25)
	])

def foreach_child_variable_event_properties_diff(
	evtA: ForEachChildVariableEventData, 
	evtB: ForEachChildVariableEventData
):
    return old_new_diff(
        special_keys,
        evtA, evtB,
        alt_names={
        	"loopIndexVariable": "Loop Index Variable", 
        	"iterableVariableName": "Iterable Variable Name",
        	"valueIteratorVariableName": "Value Iterator Variable Name",
        	"keyIteratorVariableName": "Key Iterator Variable Name"
        }
    )

def foreach_child_variable_diff(
	evtA: ForEachChildVariableEventData, 
	evtB: ForEachChildVariableEventData
):
	actions = diff_instructions(evtA["actions"],evtB["actions"])
	conditions = diff_instructions(evtA["conditions"],evtB["conditions"])
	variables = context_aware_variable_diff(evtA.get("variables"),evtB.get("variables"))
	properties = basic_event_properties_diff(evtA,evtB)
	special_properties = foreach_child_variable_event_properties_diff(evtA,evtB)
	return ForEachChildVariableEventDiff(
		actions=actions,
		conditions=conditions,
		type="ForeachChildVariable Event",
		variables=variables,
		properties=properties,
		special_properties=special_properties,
	)
