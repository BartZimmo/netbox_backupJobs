from typing import Annotated

import strawberry
import strawberry_django
from netbox.graphql.types import NetBoxObjectType

from netbox_backupjobs.models import BackupJob, BackupCopyJob
from netbox_backupjobs.graphql.filters import BackupJobFilter, BackupCopyJobFilter


# Relation fields must be annotated explicitly: with fields='__all__' alone, strawberry-django
# resolves foreign keys to a bare DjangoModelType (pk only) and omits many-to-many fields.

@strawberry_django.type(BackupJob, fields='__all__', filters=BackupJobFilter)
class BackupJobType(NetBoxObjectType):
    virtual_machines: list[Annotated["VirtualMachineType", strawberry.lazy('virtualization.graphql.types')]]
    backup_server_ip: Annotated["IPAddressType", strawberry.lazy('ipam.graphql.types')] | None
    after_job_name: Annotated["BackupJobType", strawberry.lazy('netbox_backupjobs.graphql.types')] | None
    preceding_jobs: list[Annotated["BackupJobType", strawberry.lazy('netbox_backupjobs.graphql.types')]]
    copy_jobs: list[Annotated["BackupCopyJobType", strawberry.lazy('netbox_backupjobs.graphql.types')]]


@strawberry_django.type(BackupCopyJob, fields='__all__', filters=BackupCopyJobFilter)
class BackupCopyJobType(NetBoxObjectType):
    backup_jobs: list[Annotated["BackupJobType", strawberry.lazy('netbox_backupjobs.graphql.types')]]
    backup_server_ip: Annotated["IPAddressType", strawberry.lazy('ipam.graphql.types')] | None
    after_job_name: Annotated["BackupCopyJobType", strawberry.lazy('netbox_backupjobs.graphql.types')] | None
    preceding_jobs: list[Annotated["BackupCopyJobType", strawberry.lazy('netbox_backupjobs.graphql.types')]]
