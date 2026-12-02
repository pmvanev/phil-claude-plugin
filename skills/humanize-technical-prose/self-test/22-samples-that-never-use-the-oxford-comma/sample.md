# Moving the logs off the old cluster

We ran the logging pipeline on one cluster for six years. It collected, parsed and stored every line
our services wrote. By last spring the cluster was full, slow and expensive to keep. This is how we
moved the logs to the new one without losing a day of them.

The first problem was volume. The pipeline took in about two billion lines a day from the web tier,
the job runners and the batch hosts. A move that paused intake for an hour would drop millions of
lines, and some of those lines were the only record of a failed payment. So the old pipeline had to
keep running while the new one learned to carry the load.

We split the work into three phases. In the first, every shipper sent its lines to both clusters. In
the second, we compared the two clusters day by day and fixed whatever differed. In the third, we
turned the old cluster off. The first phase took a week. The second took most of the summer, because
the differences were small, many and hard to explain.

Most differences came from parsing. The old parser trimmed trailing spaces, folded tabs into spaces
and dropped lines it could not read. The new one kept every byte. A line that looked the same on a
screen hashed differently in the two clusters, and our comparison flagged it as missing. We spent two
weeks on whitespace before we wrote the comparison to ignore it.

A smaller set came from time. The old cluster stored each line in the time zone of the host that
wrote it, while the new one stored everything in UTC. A query for one hour of logs returned
different lines from each cluster on any host outside UTC. We moved the saved searches to UTC
first, then the dashboards and then the alerts, so nobody saw two answers to the same question.

The last set came from retention. The old cluster kept thirty days of debug lines, ninety days of
info lines and a year of errors. The new one kept everything for ninety days unless told otherwise.
For a month the new cluster held debug lines the old one had already deleted, and the comparison
counted each of them as extra. Once we set the same retention on both, the counts agreed to within a
few lines a day.

Turning off the old cluster took an afternoon. We stopped the shippers writing to it, watched new
cluster's intake for an hour and saw nothing change. Then we kept the old disks for another month in
case someone needed a line we had missed. Nobody asked for one, and we deleted the disks in October.

If I did it again I would write the comparison first. We wrote it only in the second phase. For the
first week of dual writes we compared clusters by hand. A script that counts lines per
service, per hour and per level would have shown the whitespace problem on the first day. It would
also have given the team a number to watch, which matters more than it sounds during a long move.

I would also set the retention rules before the first line arrived. Retention looks like a storage
setting. It changes what a query returns, and two clusters with different rules will never agree
on a count. We learned that from the comparison, which is the right place to learn it, but a month
later than we needed to.

The move cost us a summer, two engineers and a fair amount of patience. It bought a cluster that is
faster, cheaper and easier to reason about. The team now reads the logs, writes the alerts and runs
the comparisons without thinking about which cluster holds what. That was the point of the move, and
it took longer than any of us planned.
