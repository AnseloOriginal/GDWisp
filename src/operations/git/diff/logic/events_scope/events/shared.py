from src.operations.git.diff.logic.per_type import old_new_diff
from src.operations.git.diff.logic.events_scope.events.instructions import diff_instructions
from src.operations.git.diff.types import StandardEventDiff
from src.operations.git.diff.logic.events_scope.instructions_score import multiple_instruction_score
from src.operations.project.types import ElseEventData, RepeatEventData, StandardEventData, WhileEventData


type GeneralEventData = StandardEventData | ElseEventData | WhileEventData | RepeatEventData

def general_event_similarity_score(evtA: GeneralEventData, evtB: GeneralEventData):
	actions = multiple_instruction_score(evtA["actions"],evtB["actions"])
	conditions = multiple_instruction_score(evtA["conditions"],evtB["conditions"])
	return (actions + conditions) / 2