from fastapi import APIRouter, Response
from models.Emp_Model import LeaveRequest
from controllers.Emp_Controller import (
    create_leave,
    get_all_leaves,
    get_leave_by_id,
    update_leave_status
)

Router = APIRouter(prefix="/leaves", tags=["Leave Management"])


# POST
@Router.post("/")
def add_leave(leave: LeaveRequest, response: Response):

    result = create_leave(leave)

    response.status_code = 201

    return {
        "isSuccess": True,
        "message": "Leave request submitted successfully",
        "leave": result
    }


# GET
@Router.get("/")
def get_leaves(leave_type: str = None):

    result = get_all_leaves(leave_type)

    return {
        "isSuccess": True,
        "message": "Leave requests fetched successfully",
        "leave": result
    }


# GET
@Router.get("/{request_id}")
def get_leave(request_id: int, response: Response):

    result = get_leave_by_id(request_id)

    if result is None:
        response.status_code = 404
        return {
            "isSuccess": False,
            "message": "Leave request not found",
            "leave": None
        }

    return {
        "isSuccess": True,
        "message": "Leave request fetched successfully",
        "leave": result
    }


# PATCH
@Router.patch("/{request_id}/status")
def update_status(request_id: int, status: str, response: Response):

    if status.lower() not in ["approved", "rejected"]:
        response.status_code = 400
        return {
            "isSuccess": False,
            "message": "Status must be approved or rejected",
            "leave": None
        }

    result = update_leave_status(request_id, status.lower())

    if result is None:
        response.status_code = 404
        return {
            "isSuccess": False,
            "message": "Leave request not found",
            "leave": None
        }

    return {
        "isSuccess": True,
        "message": "Leave status updated successfully",
        "leave": result
    }
