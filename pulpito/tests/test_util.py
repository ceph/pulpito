from pulpito.controllers import util


class TestUtil(object):
    def test_run_status_class(self):
        run = {'status': 'pass'}
        util.set_run_status_class(run)
        assert run['status_class'] == 'success'

    def test_run_scheduled(self):
        run = {'scheduled': '2014-03-18 21:29:46.351053'}
        util.set_run_time_info(run)
        assert run['scheduled'] == '2014-03-18 21:29:46'

    def test_run_started(self):
        run = {'started': '2014-03-18 21:29:46.351053', 'status': 'running'}
        util.set_run_time_info(run)
        assert 'runtime' in run

    def test_job_log_dir(self):
        job = {'log_href': 'https://qa.example/teuthology/run/123/teuthology.log'}
        util.prettify_job(job)
        assert job['log_dir'] == 'https://qa.example/teuthology/run/123/'

    def test_job_without_log(self):
        job = {'log_href': None}
        util.prettify_job(job)
        assert 'log_dir' not in job

    def test_run_log_dir(self):
        run = {
            'status': 'finished fail',
            'jobs': [
                {'log_href': ''},
                {'log_href': 'https://qa.example/teuthology/run/123/teuthology.log'},
            ],
        }
        util.set_run_log_dir(run)
        assert run['log_dir'] == 'https://qa.example/teuthology/run/'
        assert run['scrape_log'] == 'https://qa.example/teuthology/run/scrape.log'

    def test_running_run_has_no_scrape_log(self):
        run = {
            'status': 'running',
            'jobs': [
                {'log_href': 'https://qa.example/teuthology/run/123/teuthology.log'},
            ],
        }
        util.set_run_log_dir(run)
        assert run['log_dir'] == 'https://qa.example/teuthology/run/'
        assert 'scrape_log' not in run

    def test_run_without_jobs(self):
        run = {'status': 'queued'}
        util.set_run_log_dir(run)
        assert 'log_dir' not in run
