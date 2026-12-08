from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EncryptionSpecification(SdkBaseModel):
    type_: str = Field(alias="type")
    """The encryption option specified for the table. You can choose one of the following KMS keys (KMS keys):
    type:AWS_OWNED_KMS_KEY - This key is owned by Amazon Keyspaces. type:CUSTOMER_MANAGED_KMS_KEY - This key is stored
    in your account and is created, owned, and managed by you. This option requires the kms_key_identifier of the KMS
    key in Amazon Resource Name (ARN) format as input. The default is type:AWS_OWNED_KMS_KEY. For more information, see
    Encryption at rest in the Amazon Keyspaces Developer Guide."""

    kms_key_identifier: Optional[str] = Field(default=UNSET, alias="kmsKeyIdentifier")
    """The Amazon Resource Name (ARN) of the customer managed KMS key, for example kms_key_identifier:ARN."""


class EncryptionSpecificationDict(TypedDict):
    type_: str
    kms_key_identifier: NotRequired[str]
