<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;

class TeacherController extends Controller
{
    /**
     * Teacher functionality is retired. Endpoints are disabled to prevent data exposure.
     */
    public function getStudents(Request $request)
    {
        abort(403, 'Teacher endpoints have been retired and disabled.');
    }

    public function getStudentDetails(Request $request, $id)
    {
        abort(403, 'Teacher endpoints have been retired and disabled.');
    }
}
