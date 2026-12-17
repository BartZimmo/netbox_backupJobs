# NetBox BackupJobs

A [NetBox](https://github.com/netbox-community/netbox) plugin to document backup jobs and backup copy jobs from Veeam Backup & Replication (developed against VBR 13).

The plugin records the most important settings of each job, such as schedule, retention and GFS (Grandfather-Father-Son) settings. It also links jobs to the NetBox virtual machines they protect, so you can see at a glance which jobs cover a VM.

## Compatibility

| Plugin release | NetBox version  |
|----------------|-----------------|
| 0.1.0          | 4.7.4 – 4.7.x   |

See [COMPATIBILITY.md](COMPATIBILITY.md) for the full matrix. NetBox requires Python 3.12 or later.

## Installation

1. Install the package into NetBox's virtual environment:

   ```bash
   source /opt/netbox/venv/bin/activate
   pip install netbox-backupjobs
   ```

   To make sure the plugin is reinstalled when NetBox is upgraded, add it to NetBox's `local_requirements.txt`:

   ```bash
   echo netbox-backupjobs >> /opt/netbox/local_requirements.txt
   ```

2. Enable the plugin in `configuration.py`:

   ```python
   PLUGINS = [
       'netbox_backupjobs',
   ]
   ```

3. Apply the database migrations and collect the static files:

   ```bash
   cd /opt/netbox/netbox
   python3 manage.py migrate netbox_backupjobs
   python3 manage.py collectstatic --no-input
   ```

4. Restart NetBox:

   ```bash
   sudo systemctl restart netbox netbox-rq
   ```

## Configuration

Settings are optional and go in `PLUGINS_CONFIG` in `configuration.py`:

```python
PLUGINS_CONFIG = {
    'netbox_backupjobs': {
        'top_level_menu': True,
    },
}
```

| Setting          | Default | Description |
|------------------|---------|-------------|
| `top_level_menu` | `True`  | Show the plugin as its own top-level "BackupJobs" menu. Set to `False` to list its items under the general "Plugins" menu instead. |

## Features

### Backup jobs

- **General**: name, job type, platform (VMware, Hyper-V, object storage), status, target, description, backup server (name and IP address), last backup result, and the original creation time and last backup end time from the backup system.
- **Virtual machines**: link a job to one or more NetBox virtual machines. The job shows its VMs and their count in a separate tab. Every virtual machine gets a **Backup Jobs** tab that lists the jobs it belongs to.
- **Retention**: restore points or days to keep, and retention of deleted VM data.
- **Storage settings**: deduplication and storage encryption.
- **Schedule**: daily, monthly, periodically (with a per-day hourly schema) or after another job.
- **Synthetic full and active full backups**: days of the week and months.
- **Health check**: weekly or monthly, with its own time and days or months.
- **GFS retention**: separate weekly, monthly and yearly retention, each with its own retention period and day, week or month.

### Backup copy jobs

- **General**: copy mode (immediate or periodic), data transfer mode (direct or through WAN accelerators), status, target, backup server and last result.
- **Source jobs**: link a copy job to the backup jobs it copies. Each backup job shows its copy jobs in a separate tab.
- **Retention, storage and GFS settings**: the same options as backup jobs, plus transaction log copy and reading the entire restore point from the source.
- **Transfer window**: continuously, or by a per-day hourly schema.
- **Schedule**: daily, monthly, periodically or after another job.

### General

- **Bulk import, edit and delete** for both job types. Bulk import accepts CSV, JSON and YAML.
- **Filtering** on most fields, plus extra filters such as "Has virtual machines" and "Has powered off virtual machines".
- **Global search**: backup jobs are indexed by name and by the names of their virtual machines, so searching for a VM name also finds the backup jobs it belongs to.
- **Tags, custom fields, journal and change log**, like other NetBox objects.
- **REST API**: available at `/api/plugins/backupjobs/backupjobs/` and `/api/plugins/backupjobs/backupcopyjobs/`.
- **GraphQL**: query `backup_job`, `backup_job_list`, `backup_copy_job` and `backup_copy_job_list`, including the linked virtual machines, copy jobs and backup server IP.

## License

MIT, see [LICENSE](LICENSE).
