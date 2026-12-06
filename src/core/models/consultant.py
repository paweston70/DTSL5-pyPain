from .account import Account
from .specialty import Specialty


class Consultant:
	"""The consultant class provides the detail for a clinical staff member who requests patients to complete questionnaires.
	"""
	def __init__(self, 
				 consultantID:int, 
				 forename:str, 
				 surname:str, 
				 specialty:Specialty | None = None, 
				 account:Account | None = None):
		"""Builds the class and inserts the required values.
		Args:
			consultantID (int): The prime identifier for this object.
			forename (str): The forename of the consultant.
			surname (str): The surname of the consultant.
			specialty (Specialty | None): The specialty of the consultant.
			account (Account | None): The account of the consultant.
		"""
		self._consultantID = consultantID
		self._forename = forename
		self._surname = surname
		self._specialty = specialty
		self._account = account
	
	@property
	def ConsultantID(self) -> int:
		"""The prime identifier for this object.
		Returns:
			Returns an int type, representing the consultant's consultant primary identifier."""
		return self._consultantID
	
	@property
	def Forename(self) -> str:
		"""The forename of the consultant.
		Returns:
			Returns a string type, representing the consultant's forename."""
		return self._forename
	
	@property
	def Surname(self) -> str:
		"""The surname of the consultant.
		Returns:
			Returns a string type, representing the consultant's surname."""
		return self._surname
	
	@property
	def Specialty(self) -> Specialty | None:
		"""The specialty of the consultant.
		Returns:
			Returns a Specialty or None, representing the consultant's specialty."""
		return self._specialty
	
	@property
	def Account(self) -> Account | None:
		"""The account of the consultant.
		Returns:
			Returns an Account or None, representing the consultant's account."""
		return self._account
