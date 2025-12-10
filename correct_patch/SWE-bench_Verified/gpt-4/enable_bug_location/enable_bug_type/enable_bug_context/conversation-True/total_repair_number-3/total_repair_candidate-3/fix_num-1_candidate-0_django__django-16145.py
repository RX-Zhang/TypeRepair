def inner_run(self, *args, **options):
    autoreload.raise_last_exception()
    threading = options['use_threading']
    shutdown_message = options.get('shutdown_message', '')
    quit_command = 'CTRL-BREAK' if sys.platform == 'win32' else 'CONTROL-C'
    if not options['skip_checks']:
        self.stdout.write('Performing system checks...\n\n')
        self.check(display_num_errors=True)
    self.check_migrations()
    now = datetime.now().strftime('%B %d, %Y - %X')
    self.stdout.write(now)
    display_addr = self.addr
    if self.addr == '0':
        display_addr = '0.0.0.0'
    elif self._raw_ipv6:
        display_addr = '[%s]' % self.addr
    self.stdout.write(
        """Django version %(version)s, using settings %(settings)r
Starting development server at %(protocol)s://%(addr)s:%(port)s/
Quit the server with %(quit_command)s."""
         % {'version': self.get_version(), 'settings': settings.SETTINGS_MODULE,
            'protocol': self.protocol, 'addr': display_addr, 'port': self.port,
            'quit_command': quit_command})
    try:
        handler = self.get_handler(*args, **options)
        run(self.addr, int(self.port), handler, ipv6=self.use_ipv6,
            threading=threading, server_cls=self.server_cls)
    except OSError as e:
        ERRORS = {errno.EACCES:
            "You don't have permission to access that port.", errno.EADDRINUSE: 
            'That port is already in use.', errno.EADDRNOTAVAIL:
            "That IP address can't be assigned to."}
        try:
            error_text = ERRORS[e.errno]
        except KeyError:
            error_text = e
        self.stderr.write('Error: %s' % error_text)
        os._exit(1)
    except KeyboardInterrupt:
        if shutdown_message:
            self.stdout.write(shutdown_message)
        sys.exit(0)
