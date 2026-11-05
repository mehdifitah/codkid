<?php

namespace App\Console\Commands;

use Illuminate\Console\Command;
use App\Services\DemoAccountService;
use App\Models\User;

class SetupDemoAccountCommand extends Command
{
    /**
     * The name and signature of the console command.
     *
     * @var string
     */
    protected $signature = 'codekid:setup-demo 
                            {--email=demo.kid@codekid.test : The login email for the demo account}
                            {--password=DemoGraduation2026! : The password for the demo account}';

    /**
     * The console command description.
     *
     * @var string
     */
    protected $description = 'Set up and initialize the dedicated graduation presentation demo student account';

    /**
     * Execute the console command.
     */
    public function handle(DemoAccountService $demoService): int
    {
        $email = (string) $this->option('email');
        $password = (string) $this->option('password');

        $this->info("Initializing CodeKid graduation presentation demo account: {$email}...");

        $user = $demoService->setupDemoUser($email, $password);

        $this->info('✓ Graduation Presentation Demo Student Account Ready!');
        $this->line("  - Student Name: {$user->name}");
        $this->line("  - Email:        {$user->email}");
        $this->line("  - Password:     {$password}");
        $this->line("  - Role:         {$user->role} (Strictly Student)");
        $this->line("  - Learning Path:{$user->age_group} (Kid Track - 12 Levels)");
        $this->line("  - Is Demo:      " . ($user->isDemo() ? 'TRUE' : 'FALSE'));
        $this->line("  - Initial State:Levels 1-11 Completed (110 XP), Level 12 Capstone Ready");
        $this->line("  - Certificate:  READY / ONE-CLICK (Pre-issued for Graduation Presentation Demo)");

        return self::SUCCESS;
    }
}
